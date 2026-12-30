# Indonésie (ID)

- Continent : Asie
- Entrées : 1377 (1373 actives, 4 inactives)
- Données : [`ID.json`](../../data/countries/ID.json)
- Notes : [`ID.md`](../../notes/ID.md)
- Sources : [`ID.md`](../../sources/ID.md)

## Informations complémentaires

# Indonésie (ID)

## Système actuel
La plaque porte en tête le code territorial (1–2 lettres), puis le numéro, puis les lettres de série. Le Perpol 7/2021 fixe les codes territoriaux et les districts qu'ils couvrent ; l'attribution des lettres de série aux Kabupaten/Kota est « diatur oleh Kapolda » et ne figure pas dans le règlement. Les lettres de série sont donc enregistrées d'après les tableaux de Wikipédia en indonésien, qui distinguent motos et voitures particulières et sont réunis ici.

Dans la plupart des territoires, la première lettre de série désigne le district (`position: embedded`). Pour Jawa Tengah (G, H, K, R, AA, AD) et Sulawesi Tenggara (DT), c'est la dernière lettre de série (`position: suffix`). Pour Kepulauan Riau (BP), les deux positions se rencontrent.

## Jeu de données
- 61 codes territoriaux actuels, vérifiés d'après le Perpol 7/2021, Wikipédia en anglais et, pour les provinces de Papouasie, d'après le Korlantas et la Polda Papua.
- Lettres de série régionales et séries spéciales écrites en entier : BM XA–XJ et XK–XZ, Semarang AAG–FAG, Balaraja VAA–VZA, VAB, VBB et XLA–XLK.
- `code` ne contient que le caractère de série, pas le préfixe. Le préfixe correspondant figure dans `notes`, car la même lettre désigne des districts différents selon le préfixe.
- Historique : BR, DF, DS, et BP pour Belitung (1917).
- Non motorisés : SB, YB, YK, KS, BS.

## Non enregistré
- Plaques gouvernementales, militaires, diplomatiques et officielles (RI, CD, RF et similaires).
- Simples lettres de série sans lien avec un district.
- Exemples coloniaux CH, SB et SOK ; SB est aujourd'hui le code des becak de Surabaya, et l'ancienne signification n'est pas attestée sous forme de liste complète.

## Lacunes
- Aucune liste officielle complète des lettres de série. detik (25.04.2024, d'après Daihatsu et Auto2000) diverge pour de nombreuses attributions, notamment Aceh, Tapanuli, les îles Riau, Jawa Timur et les territoires de Papouasie avant 2024. Les données retenues sont celles de Wikipédia en indonésien, et non celles de la liste divergente.
- Contradictoires au sein même du tableau de Wikipédia et donc omis : AG K et AG O, DR D, KT J et KT S.
- PG : Mamberamo Tengah et Yalimo sans lettre (`-*`). PS : Asmat et Mappi sans lettre.
- Les anciennes lettres PA des districts détachés en 2024 ne figurent plus dans le tableau PA actuel et n'ont pas été reconstituées.
- Le Perpol 7/2021 classe Mojokerto et Jombang sous W ; les tableaux des plaques et Wikipédia en anglais les classent sous S. Les tableaux des plaques ont été repris.
- Ibu Kota Nusantara n'a pas de code propre dans les sources vérifiées ; le territoire relève de KT.
- Aucune confirmation distincte n'indique si les codes des becak et des calèches font encore l'objet de nouvelles attributions en 2026.

## Sources

# Sources ID

- https://id.wikipedia.org/wiki/Tanda_Nomor_Kendaraan_Bermotor_Indonesia
- https://en.wikipedia.org/wiki/Vehicle_registration_plates_of_Indonesia
- https://peraturan.bpk.go.id/Download/219644/Perpol%20No.%207%20th%202021%20ttg%20regident_lampiran.pdf
- https://korlantas.polri.go.id/kode-pelat-nomor-kendaraan-3-provinsi-di-papua-berubah/
- https://tribratanews.papua.polri.go.id/launching-nomor-registrasi-kendaraan-bermotor-di-papua-pegunungan/
- https://rri.co.id/wamena/regional/1070172/pemprov-papua-pegunungan-launching-plat-nomor-kendaraan-pg
- https://oto.detik.com/berita/d-7309433/kode-plat-nomor-belakang-kendaraan-komponen-dan-wilayahnya

## Codes d'immatriculation

| Code | Position | Type | Région | Région de rattachement | Actif | Notes |
| --- | --- | --- | --- | --- | --- | --- |
| BL | prefix | letters | Aceh | Indonesien | oui | Code provincial selon le Perpol 7/2021 et les tableaux de Wikipédia. |
| BB | prefix | letters | Sumatera Utara bagian Barat | Sumatera Utara | oui | Partie occidentale, ancienne résidence de Tapanuli. |
| BK | prefix | letters | Sumatera Utara bagian Timur | Sumatera Utara | oui | Partie orientale, y compris Medan. |
| BA | prefix | letters | Sumatera Barat | Indonesien | oui | Code provincial. |
| BM | prefix | letters | Riau | Indonesien | oui | Code provincial. |
| BP | prefix | letters | Kepulauan Riau | Indonesien | oui | Code provincial. Historiquement, BP désignait Belitung. |
| BH | prefix | letters | Jambi | Indonesien | oui | Code provincial. |
| BG | prefix | letters | Sumatera Selatan | Indonesien | oui | Code provincial. |
| BD | prefix | letters | Bengkulu | Indonesien | oui | Code provincial. |
| BE | prefix | letters | Lampung | Indonesien | oui | Code provincial. |
| BN | prefix | letters | Kepulauan Bangka Belitung | Indonesien | oui | Code provincial. |
| A | prefix | letters | Banten | Indonesien | oui | Sans la partie orientale du Kabupaten Tangerang, qui relève de B. |
| B | prefix | letters | DKI Jakarta und Umland | Indonesien | oui | Jakarta, Kepulauan Seribu, Depok, Bekasi, ainsi que Kota Tangerang, Tangerang Selatan et la partie orientale du Kabupaten Tangerang. |
| D | prefix | letters | Jawa Barat, Priangan Tengah | Jawa Barat | oui | Bandung, Cimahi, Kabupaten Bandung et Bandung Barat. |
| E | prefix | letters | Jawa Barat, Cirebon | Jawa Barat | oui | Cirebon, Indramayu, Majalengka et Kuningan. |
| F | prefix | letters | Jawa Barat, Bogor und Priangan Barat | Jawa Barat | oui | Bogor, Sukabumi et Cianjur. |
| T | prefix | letters | Jawa Barat, Karawang | Jawa Barat | oui | Purwakarta, Karawang et Subang. |
| Z | prefix | letters | Jawa Barat, Priangan Timur | Jawa Barat | oui | Garut, Tasikmalaya, Ciamis, Pangandaran, Banjar et Sumedang. |
| G | prefix | letters | Jawa Tengah, Pekalongan | Jawa Tengah | oui | La lettre de district se trouve à la fin de la série. |
| H | prefix | letters | Jawa Tengah, Semarang | Jawa Tengah | oui | La lettre de district se trouve à la fin de la série. |
| K | prefix | letters | Jawa Tengah, Pati | Jawa Tengah | oui | Pati, Kudus, Jepara, Rembang, Blora et Grobogan. La lettre de district se trouve à la fin de la série. |
| R | prefix | letters | Jawa Tengah, Banyumas | Jawa Tengah | oui | Banyumas, Cilacap, Purbalingga et Banjarnegara. La lettre de district se trouve à la fin de la série. |
| AA | prefix | letters | Jawa Tengah, Kedu | Jawa Tengah | oui | Magelang, Purworejo, Kebumen, Temanggung et Wonosobo. La lettre de district se trouve à la fin de la série. |
| AD | prefix | letters | Jawa Tengah, Surakarta | Jawa Tengah | oui | Surakarta, Sukoharjo, Klaten, Boyolali, Sragen, Karanganyar et Wonogiri. La lettre de district se trouve à la fin de la série. |
| AB | prefix | letters | Daerah Istimewa Yogyakarta | Indonesien | oui | Code provincial. |
| L | prefix | letters | Kota Surabaya | Jawa Timur | oui | Uniquement la ville de Surabaya. |
| M | prefix | letters | Pulau Madura | Jawa Timur | oui | Pamekasan, Bangkalan, Sampang et Sumenep. |
| N | prefix | letters | Jawa Timur, Malang | Jawa Timur | oui | Malang, Probolinggo, Pasuruan, Lumajang et Batu. |
| P | prefix | letters | Jawa Timur, Besuki | Jawa Timur | oui | Bondowoso, Situbondo, Jember et Banyuwangi. |
| S | prefix | letters | Jawa Timur, Bojonegoro | Jawa Timur | oui | Bojonegoro, Tuban, Lamongan, Mojokerto et Jombang. Le Perpol 7/2021 mentionne encore Mojokerto et Jombang sous W. |
| W | prefix | letters | Jawa Timur, Gresik und Sidoarjo | Jawa Timur | oui | Tableaux des plaques actuels : Gresik et Sidoarjo. Le Perpol 7/2021 mentionne en outre Mojokerto et Jombang. |
| AE | prefix | letters | Jawa Timur, Madiun | Jawa Timur | oui | Madiun, Ngawi, Magetan, Ponorogo et Pacitan. |
| AG | prefix | letters | Jawa Timur, Kediri | Jawa Timur | oui | Kediri, Blitar, Tulungagung, Nganjuk et Trenggalek. |
| DK | prefix | letters | Bali | Indonesien | oui | Code provincial. |
| DR | prefix | letters | Pulau Lombok | Nusa Tenggara Barat | oui | Lombok, y compris Mataram. |
| EA | prefix | letters | Pulau Sumbawa | Nusa Tenggara Barat | oui | Sumbawa, Sumbawa Barat, Dompu et Bima. |
| DH | prefix | letters | Pulau Timor | Nusa Tenggara Timur | oui | Timor, Rote, Sabu et Kupang. |
| EB | prefix | letters | Flores, Alor und Lembata | Nusa Tenggara Timur | oui | Flores et les îles environnantes, y compris Alor et Lembata. |
| ED | prefix | letters | Pulau Sumba | Nusa Tenggara Timur | oui | Les quatre Kabupaten de Sumba. |
| KB | prefix | letters | Kalimantan Barat | Indonesien | oui | Code provincial, successeur de BR. |
| KH | prefix | letters | Kalimantan Tengah | Indonesien | oui | Code provincial. |
| DA | prefix | letters | Kalimantan Selatan | Indonesien | oui | Code provincial. |
| KT | prefix | letters | Kalimantan Timur | Indonesien | oui | Code provincial. Ibu Kota Nusantara n'a pas de code propre et se trouve dans le territoire KT. |
| KU | prefix | letters | Kalimantan Utara | Indonesien | oui | Code provincial. |
| DB | prefix | letters | Sulawesi Utara, Festland | Sulawesi Utara | oui | Partie principale de Sulawesi Utara. |
| DL | prefix | letters | Sulawesi Utara, Inseln | Sulawesi Utara | oui | Sangihe, Talaud et Siau Tagulandang Biaro. Le Perpol 7/2021 mentionne encore l'ancienne division Sangihe Talaud. |
| DN | prefix | letters | Sulawesi Tengah | Indonesien | oui | Code provincial. |
| DD | prefix | letters | Sulawesi Selatan bagian selatan | Sulawesi Selatan | oui | Makassar et le sud de la province. |
| DW | prefix | letters | Sulawesi Selatan bagian tengah | Sulawesi Selatan | oui | Bone, Wajo, Soppeng et Sinjai. |
| DP | prefix | letters | Sulawesi Selatan bagian utara | Sulawesi Selatan | oui | Nord de la province, y compris Parepare, Palopo et Toraja. |
| DT | prefix | letters | Sulawesi Tenggara | Indonesien | oui | Code provincial. La lettre de district se trouve à la fin de la série. |
| DM | prefix | letters | Gorontalo | Indonesien | oui | Code provincial. |
| DC | prefix | letters | Sulawesi Barat | Indonesien | oui | Code provincial. |
| DE | prefix | letters | Maluku | Indonesien | oui | Code provincial. |
| DG | prefix | letters | Maluku Utara | Indonesien | oui | Code provincial. |
| PA | prefix | letters | Papua | Indonesien | oui | Depuis les scissions de 2024, uniquement ce qui reste de la province de Papua. |
| PB | prefix | letters | Papua Barat | Indonesien | oui | Depuis mai 2024, sans Papua Barat Daya. |
| PG | prefix | letters | Papua Pegunungan | Indonesien | oui | Depuis le 24.10.2024, auparavant PA. |
| PS | prefix | letters | Papua Selatan | Indonesien | oui | Depuis juillet 2024, auparavant PA. |
| PT | prefix | letters | Papua Tengah | Indonesien | oui | Depuis août 2024, auparavant PA. |
| PY | prefix | letters | Papua Barat Daya | Indonesien | oui | Depuis mai 2024, auparavant PB. |
| A | embedded | letters | Kota Serang | Banten | oui | Caractère de série associé au préfixe A. Désigne le district et se trouve au début de la série qui suit le numéro. |
| B | embedded | letters | Kota Serang | Banten | oui | Caractère de série associé au préfixe A. Désigne le district et se trouve au début de la série qui suit le numéro. |
| C | embedded | letters | Kota Serang | Banten | oui | Caractère de série associé au préfixe A. Désigne le district et se trouve au début de la série qui suit le numéro. |
| D | embedded | letters | Kota Serang | Banten | oui | Caractère de série associé au préfixe A. Désigne le district et se trouve au début de la série qui suit le numéro. |
| E | embedded | letters | Kabupaten Serang | Banten | oui | Caractère de série associé au préfixe A. Désigne le district et se trouve au début de la série qui suit le numéro. |
| F | embedded | letters | Kabupaten Serang | Banten | oui | Caractère de série associé au préfixe A. Désigne le district et se trouve au début de la série qui suit le numéro. |
| G | embedded | letters | Kabupaten Serang | Banten | oui | Caractère de série associé au préfixe A. Désigne le district et se trouve au début de la série qui suit le numéro. |
| H | embedded | letters | Kabupaten Serang | Banten | oui | Caractère de série associé au préfixe A. Désigne le district et se trouve au début de la série qui suit le numéro. |
| I | embedded | letters | Kabupaten Serang | Banten | oui | Caractère de série associé au préfixe A. Désigne le district et se trouve au début de la série qui suit le numéro. Attesté dans le tableau uniquement pour les motos. |
| J | embedded | letters | Kabupaten Pandeglang | Banten | oui | Caractère de série associé au préfixe A. Désigne le district et se trouve au début de la série qui suit le numéro. |
| K | embedded | letters | Kabupaten Pandeglang | Banten | oui | Caractère de série associé au préfixe A. Désigne le district et se trouve au début de la série qui suit le numéro. |
| L | embedded | letters | Kabupaten Pandeglang | Banten | oui | Caractère de série associé au préfixe A. Désigne le district et se trouve au début de la série qui suit le numéro. |
| M | embedded | letters | Kabupaten Pandeglang | Banten | oui | Caractère de série associé au préfixe A. Désigne le district et se trouve au début de la série qui suit le numéro. |
| N | embedded | letters | Kabupaten Lebak | Banten | oui | Caractère de série associé au préfixe A. Désigne le district et se trouve au début de la série qui suit le numéro. |
| O | embedded | letters | Kabupaten Lebak | Banten | oui | Caractère de série associé au préfixe A. Désigne le district et se trouve au début de la série qui suit le numéro. |
| P | embedded | letters | Kabupaten Lebak | Banten | oui | Caractère de série associé au préfixe A. Désigne le district et se trouve au début de la série qui suit le numéro. |
| Q | embedded | letters | Kabupaten Lebak | Banten | oui | Caractère de série associé au préfixe A. Désigne le district et se trouve au début de la série qui suit le numéro. |
| R | embedded | letters | Kota Cilegon | Banten | oui | Caractère de série associé au préfixe A. Désigne le district et se trouve au début de la série qui suit le numéro. |
| S | embedded | letters | Kota Cilegon | Banten | oui | Caractère de série associé au préfixe A. Désigne le district et se trouve au début de la série qui suit le numéro. |
| T | embedded | letters | Kota Cilegon | Banten | oui | Caractère de série associé au préfixe A. Désigne le district et se trouve au début de la série qui suit le numéro. |
| U | embedded | letters | Kota Cilegon | Banten | oui | Caractère de série associé au préfixe A. Désigne le district et se trouve au début de la série qui suit le numéro. |
| V | embedded | letters | Kabupaten Tangerang, Samsat Balaraja | Banten | oui | Caractère de série associé au préfixe A. Désigne le district et se trouve au début de la série qui suit le numéro. Attesté dans le tableau uniquement pour les motos. District Samsat selon Wikipédia. |
| W | embedded | letters | Kabupaten Tangerang, Samsat Balaraja | Banten | oui | Caractère de série associé au préfixe A. Désigne le district et se trouve au début de la série qui suit le numéro. Attesté dans le tableau uniquement pour les motos. District Samsat selon Wikipédia. |
| X | embedded | letters | Kabupaten Tangerang, Samsat Balaraja | Banten | oui | Caractère de série associé au préfixe A. Désigne le district et se trouve au début de la série qui suit le numéro. Attesté dans le tableau uniquement pour les motos. District Samsat selon Wikipédia. |
| Y | embedded | letters | Kabupaten Tangerang, Samsat Balaraja | Banten | oui | Caractère de série associé au préfixe A. Désigne le district et se trouve au début de la série qui suit le numéro. Attesté dans le tableau uniquement pour les motos. District Samsat selon Wikipédia. |
| Z | embedded | letters | Kabupaten Tangerang, Samsat Balaraja | Banten | oui | Caractère de série associé au préfixe A. Désigne le district et se trouve au début de la série qui suit le numéro. Attesté dans le tableau uniquement pour les motos. District Samsat selon Wikipédia. |
| VAA | suffix | letters | Kabupaten Tangerang, Samsat Balaraja | Banten | oui | Caractère de série associé au préfixe A. Désigne le district et se trouve à la fin de la série. Attesté dans le tableau uniquement pour les voitures particulières. District Samsat selon Wikipédia. Série pour voitures particulières du Samsat Balaraja. |
| VAB | suffix | letters | Kabupaten Tangerang, Samsat Balaraja | Banten | oui | Caractère de série associé au préfixe A. Désigne le district et se trouve à la fin de la série. Attesté dans le tableau uniquement pour les voitures particulières. District Samsat selon Wikipédia. La plage VAB-VBB a été interprétée comme ses deux extrémités, qui ont les mêmes lettres initiale et finale. |
| VBA | suffix | letters | Kabupaten Tangerang, Samsat Balaraja | Banten | oui | Caractère de série associé au préfixe A. Désigne le district et se trouve à la fin de la série. Attesté dans le tableau uniquement pour les voitures particulières. District Samsat selon Wikipédia. Série pour voitures particulières du Samsat Balaraja. |
| VBB | suffix | letters | Kabupaten Tangerang, Samsat Balaraja | Banten | oui | Caractère de série associé au préfixe A. Désigne le district et se trouve à la fin de la série. Attesté dans le tableau uniquement pour les voitures particulières. District Samsat selon Wikipédia. La plage VAB-VBB a été interprétée comme ses deux extrémités, qui ont les mêmes lettres initiale et finale. |
| VCA | suffix | letters | Kabupaten Tangerang, Samsat Balaraja | Banten | oui | Caractère de série associé au préfixe A. Désigne le district et se trouve à la fin de la série. Attesté dans le tableau uniquement pour les voitures particulières. District Samsat selon Wikipédia. Série pour voitures particulières du Samsat Balaraja. |
| VDA | suffix | letters | Kabupaten Tangerang, Samsat Balaraja | Banten | oui | Caractère de série associé au préfixe A. Désigne le district et se trouve à la fin de la série. Attesté dans le tableau uniquement pour les voitures particulières. District Samsat selon Wikipédia. Série pour voitures particulières du Samsat Balaraja. |
| VEA | suffix | letters | Kabupaten Tangerang, Samsat Balaraja | Banten | oui | Caractère de série associé au préfixe A. Désigne le district et se trouve à la fin de la série. Attesté dans le tableau uniquement pour les voitures particulières. District Samsat selon Wikipédia. Série pour voitures particulières du Samsat Balaraja. |
| VFA | suffix | letters | Kabupaten Tangerang, Samsat Balaraja | Banten | oui | Caractère de série associé au préfixe A. Désigne le district et se trouve à la fin de la série. Attesté dans le tableau uniquement pour les voitures particulières. District Samsat selon Wikipédia. Série pour voitures particulières du Samsat Balaraja. |
| VGA | suffix | letters | Kabupaten Tangerang, Samsat Balaraja | Banten | oui | Caractère de série associé au préfixe A. Désigne le district et se trouve à la fin de la série. Attesté dans le tableau uniquement pour les voitures particulières. District Samsat selon Wikipédia. Série pour voitures particulières du Samsat Balaraja. |
| VHA | suffix | letters | Kabupaten Tangerang, Samsat Balaraja | Banten | oui | Caractère de série associé au préfixe A. Désigne le district et se trouve à la fin de la série. Attesté dans le tableau uniquement pour les voitures particulières. District Samsat selon Wikipédia. Série pour voitures particulières du Samsat Balaraja. |
| VIA | suffix | letters | Kabupaten Tangerang, Samsat Balaraja | Banten | oui | Caractère de série associé au préfixe A. Désigne le district et se trouve à la fin de la série. Attesté dans le tableau uniquement pour les voitures particulières. District Samsat selon Wikipédia. Série pour voitures particulières du Samsat Balaraja. |
| VJA | suffix | letters | Kabupaten Tangerang, Samsat Balaraja | Banten | oui | Caractère de série associé au préfixe A. Désigne le district et se trouve à la fin de la série. Attesté dans le tableau uniquement pour les voitures particulières. District Samsat selon Wikipédia. Série pour voitures particulières du Samsat Balaraja. |
| VKA | suffix | letters | Kabupaten Tangerang, Samsat Balaraja | Banten | oui | Caractère de série associé au préfixe A. Désigne le district et se trouve à la fin de la série. Attesté dans le tableau uniquement pour les voitures particulières. District Samsat selon Wikipédia. Série pour voitures particulières du Samsat Balaraja. |
| VLA | suffix | letters | Kabupaten Tangerang, Samsat Balaraja | Banten | oui | Caractère de série associé au préfixe A. Désigne le district et se trouve à la fin de la série. Attesté dans le tableau uniquement pour les voitures particulières. District Samsat selon Wikipédia. Série pour voitures particulières du Samsat Balaraja. |
| VMA | suffix | letters | Kabupaten Tangerang, Samsat Balaraja | Banten | oui | Caractère de série associé au préfixe A. Désigne le district et se trouve à la fin de la série. Attesté dans le tableau uniquement pour les voitures particulières. District Samsat selon Wikipédia. Série pour voitures particulières du Samsat Balaraja. |
| VNA | suffix | letters | Kabupaten Tangerang, Samsat Balaraja | Banten | oui | Caractère de série associé au préfixe A. Désigne le district et se trouve à la fin de la série. Attesté dans le tableau uniquement pour les voitures particulières. District Samsat selon Wikipédia. Série pour voitures particulières du Samsat Balaraja. |
| VOA | suffix | letters | Kabupaten Tangerang, Samsat Balaraja | Banten | oui | Caractère de série associé au préfixe A. Désigne le district et se trouve à la fin de la série. Attesté dans le tableau uniquement pour les voitures particulières. District Samsat selon Wikipédia. Série pour voitures particulières du Samsat Balaraja. |
| VPA | suffix | letters | Kabupaten Tangerang, Samsat Balaraja | Banten | oui | Caractère de série associé au préfixe A. Désigne le district et se trouve à la fin de la série. Attesté dans le tableau uniquement pour les voitures particulières. District Samsat selon Wikipédia. Série pour voitures particulières du Samsat Balaraja. |
| VQA | suffix | letters | Kabupaten Tangerang, Samsat Balaraja | Banten | oui | Caractère de série associé au préfixe A. Désigne le district et se trouve à la fin de la série. Attesté dans le tableau uniquement pour les voitures particulières. District Samsat selon Wikipédia. Série pour voitures particulières du Samsat Balaraja. |
| VRA | suffix | letters | Kabupaten Tangerang, Samsat Balaraja | Banten | oui | Caractère de série associé au préfixe A. Désigne le district et se trouve à la fin de la série. Attesté dans le tableau uniquement pour les voitures particulières. District Samsat selon Wikipédia. Série pour voitures particulières du Samsat Balaraja. |
| VSA | suffix | letters | Kabupaten Tangerang, Samsat Balaraja | Banten | oui | Caractère de série associé au préfixe A. Désigne le district et se trouve à la fin de la série. Attesté dans le tableau uniquement pour les voitures particulières. District Samsat selon Wikipédia. Série pour voitures particulières du Samsat Balaraja. |
| VTA | suffix | letters | Kabupaten Tangerang, Samsat Balaraja | Banten | oui | Caractère de série associé au préfixe A. Désigne le district et se trouve à la fin de la série. Attesté dans le tableau uniquement pour les voitures particulières. District Samsat selon Wikipédia. Série pour voitures particulières du Samsat Balaraja. |
| VUA | suffix | letters | Kabupaten Tangerang, Samsat Balaraja | Banten | oui | Caractère de série associé au préfixe A. Désigne le district et se trouve à la fin de la série. Attesté dans le tableau uniquement pour les voitures particulières. District Samsat selon Wikipédia. Série pour voitures particulières du Samsat Balaraja. |
| VVA | suffix | letters | Kabupaten Tangerang, Samsat Balaraja | Banten | oui | Caractère de série associé au préfixe A. Désigne le district et se trouve à la fin de la série. Attesté dans le tableau uniquement pour les voitures particulières. District Samsat selon Wikipédia. Série pour voitures particulières du Samsat Balaraja. |
| VWA | suffix | letters | Kabupaten Tangerang, Samsat Balaraja | Banten | oui | Caractère de série associé au préfixe A. Désigne le district et se trouve à la fin de la série. Attesté dans le tableau uniquement pour les voitures particulières. District Samsat selon Wikipédia. Série pour voitures particulières du Samsat Balaraja. |
| VXA | suffix | letters | Kabupaten Tangerang, Samsat Balaraja | Banten | oui | Caractère de série associé au préfixe A. Désigne le district et se trouve à la fin de la série. Attesté dans le tableau uniquement pour les voitures particulières. District Samsat selon Wikipédia. Série pour voitures particulières du Samsat Balaraja. |
| VYA | suffix | letters | Kabupaten Tangerang, Samsat Balaraja | Banten | oui | Caractère de série associé au préfixe A. Désigne le district et se trouve à la fin de la série. Attesté dans le tableau uniquement pour les voitures particulières. District Samsat selon Wikipédia. Série pour voitures particulières du Samsat Balaraja. |
| VZA | suffix | letters | Kabupaten Tangerang, Samsat Balaraja | Banten | oui | Caractère de série associé au préfixe A. Désigne le district et se trouve à la fin de la série. Attesté dans le tableau uniquement pour les voitures particulières. District Samsat selon Wikipédia. Série pour voitures particulières du Samsat Balaraja. |
| XLA | suffix | letters | Kabupaten Tangerang, Samsat Balaraja | Banten | oui | Caractère de série associé au préfixe A. Désigne le district et se trouve à la fin de la série. Attesté dans le tableau uniquement pour les voitures particulières. District Samsat selon Wikipédia. Série pour voitures particulières du Samsat Balaraja. |
| XLB | suffix | letters | Kabupaten Tangerang, Samsat Balaraja | Banten | oui | Caractère de série associé au préfixe A. Désigne le district et se trouve à la fin de la série. Attesté dans le tableau uniquement pour les voitures particulières. District Samsat selon Wikipédia. Série pour voitures particulières du Samsat Balaraja. |
| XLC | suffix | letters | Kabupaten Tangerang, Samsat Balaraja | Banten | oui | Caractère de série associé au préfixe A. Désigne le district et se trouve à la fin de la série. Attesté dans le tableau uniquement pour les voitures particulières. District Samsat selon Wikipédia. Série pour voitures particulières du Samsat Balaraja. |
| XLD | suffix | letters | Kabupaten Tangerang, Samsat Balaraja | Banten | oui | Caractère de série associé au préfixe A. Désigne le district et se trouve à la fin de la série. Attesté dans le tableau uniquement pour les voitures particulières. District Samsat selon Wikipédia. Série pour voitures particulières du Samsat Balaraja. |
| XLE | suffix | letters | Kabupaten Tangerang, Samsat Balaraja | Banten | oui | Caractère de série associé au préfixe A. Désigne le district et se trouve à la fin de la série. Attesté dans le tableau uniquement pour les voitures particulières. District Samsat selon Wikipédia. Série pour voitures particulières du Samsat Balaraja. |
| XLF | suffix | letters | Kabupaten Tangerang, Samsat Balaraja | Banten | oui | Caractère de série associé au préfixe A. Désigne le district et se trouve à la fin de la série. Attesté dans le tableau uniquement pour les voitures particulières. District Samsat selon Wikipédia. Série pour voitures particulières du Samsat Balaraja. |
| XLG | suffix | letters | Kabupaten Tangerang, Samsat Balaraja | Banten | oui | Caractère de série associé au préfixe A. Désigne le district et se trouve à la fin de la série. Attesté dans le tableau uniquement pour les voitures particulières. District Samsat selon Wikipédia. Série pour voitures particulières du Samsat Balaraja. |
| XLH | suffix | letters | Kabupaten Tangerang, Samsat Balaraja | Banten | oui | Caractère de série associé au préfixe A. Désigne le district et se trouve à la fin de la série. Attesté dans le tableau uniquement pour les voitures particulières. District Samsat selon Wikipédia. Série pour voitures particulières du Samsat Balaraja. |
| XLI | suffix | letters | Kabupaten Tangerang, Samsat Balaraja | Banten | oui | Caractère de série associé au préfixe A. Désigne le district et se trouve à la fin de la série. Attesté dans le tableau uniquement pour les voitures particulières. District Samsat selon Wikipédia. Série pour voitures particulières du Samsat Balaraja. |
| XLJ | suffix | letters | Kabupaten Tangerang, Samsat Balaraja | Banten | oui | Caractère de série associé au préfixe A. Désigne le district et se trouve à la fin de la série. Attesté dans le tableau uniquement pour les voitures particulières. District Samsat selon Wikipédia. Série pour voitures particulières du Samsat Balaraja. |
| XLK | suffix | letters | Kabupaten Tangerang, Samsat Balaraja | Banten | oui | Caractère de série associé au préfixe A. Désigne le district et se trouve à la fin de la série. Attesté dans le tableau uniquement pour les voitures particulières. District Samsat selon Wikipédia. Série pour voitures particulières du Samsat Balaraja. |
| A | suffix | letters | Kota Magelang | Jawa Tengah | oui | Caractère de série associé au préfixe AA. Désigne le district et se trouve à la fin de la série. |
| B | suffix | letters | Kabupaten Magelang | Jawa Tengah | oui | Caractère de série associé au préfixe AA. Désigne le district et se trouve à la fin de la série. |
| C | suffix | letters | Purworejo | Jawa Tengah | oui | Caractère de série associé au préfixe AA. Désigne le district et se trouve à la fin de la série. |
| D | suffix | letters | Kebumen | Jawa Tengah | oui | Caractère de série associé au préfixe AA. Désigne le district et se trouve à la fin de la série. |
| E | suffix | letters | Temanggung | Jawa Tengah | oui | Caractère de série associé au préfixe AA. Désigne le district et se trouve à la fin de la série. |
| F | suffix | letters | Wonosobo | Jawa Tengah | oui | Caractère de série associé au préfixe AA. Désigne le district et se trouve à la fin de la série. |
| G | suffix | letters | Kabupaten Magelang | Jawa Tengah | oui | Caractère de série associé au préfixe AA. Désigne le district et se trouve à la fin de la série. |
| H | suffix | letters | Kota Magelang | Jawa Tengah | oui | Caractère de série associé au préfixe AA. Désigne le district et se trouve à la fin de la série. |
| J | suffix | letters | Kebumen | Jawa Tengah | oui | Caractère de série associé au préfixe AA. Désigne le district et se trouve à la fin de la série. |
| K | suffix | letters | Kabupaten Magelang | Jawa Tengah | oui | Caractère de série associé au préfixe AA. Désigne le district et se trouve à la fin de la série. |
| L | suffix | letters | Purworejo | Jawa Tengah | oui | Caractère de série associé au préfixe AA. Désigne le district et se trouve à la fin de la série. |
| M | suffix | letters | Kebumen | Jawa Tengah | oui | Caractère de série associé au préfixe AA. Désigne le district et se trouve à la fin de la série. |
| N | suffix | letters | Temanggung | Jawa Tengah | oui | Caractère de série associé au préfixe AA. Désigne le district et se trouve à la fin de la série. |
| O | suffix | letters | Kabupaten Magelang | Jawa Tengah | oui | Caractère de série associé au préfixe AA. Désigne le district et se trouve à la fin de la série. |
| P | suffix | letters | Wonosobo | Jawa Tengah | oui | Caractère de série associé au préfixe AA. Désigne le district et se trouve à la fin de la série. |
| Q | suffix | letters | Purworejo | Jawa Tengah | oui | Caractère de série associé au préfixe AA. Désigne le district et se trouve à la fin de la série. |
| S | suffix | letters | Kota Magelang | Jawa Tengah | oui | Caractère de série associé au préfixe AA. Désigne le district et se trouve à la fin de la série. |
| T | suffix | letters | Kabupaten Magelang | Jawa Tengah | oui | Caractère de série associé au préfixe AA. Désigne le district et se trouve à la fin de la série. Attesté dans le tableau uniquement pour les motos. |
| U | suffix | letters | Kota Magelang | Jawa Tengah | oui | Caractère de série associé au préfixe AA. Désigne le district et se trouve à la fin de la série. |
| V | suffix | letters | Purworejo | Jawa Tengah | oui | Caractère de série associé au préfixe AA. Désigne le district et se trouve à la fin de la série. |
| W | suffix | letters | Kebumen | Jawa Tengah | oui | Caractère de série associé au préfixe AA. Désigne le district et se trouve à la fin de la série. |
| Y | suffix | letters | Temanggung | Jawa Tengah | oui | Caractère de série associé au préfixe AA. Désigne le district et se trouve à la fin de la série. |
| Z | suffix | letters | Wonosobo | Jawa Tengah | oui | Caractère de série associé au préfixe AA. Désigne le district et se trouve à la fin de la série. |
| A | embedded | letters | Kota Yogyakarta | Daerah Istimewa Yogyakarta | oui | Caractère de série associé au préfixe AB. Désigne le district et se trouve au début de la série qui suit le numéro. |
| B | embedded | letters | Bantul | Daerah Istimewa Yogyakarta | oui | Caractère de série associé au préfixe AB. Désigne le district et se trouve au début de la série qui suit le numéro. |
| C | embedded | letters | Kulon Progo | Daerah Istimewa Yogyakarta | oui | Caractère de série associé au préfixe AB. Désigne le district et se trouve au début de la série qui suit le numéro. |
| D | embedded | letters | Gunungkidul | Daerah Istimewa Yogyakarta | oui | Caractère de série associé au préfixe AB. Désigne le district et se trouve au début de la série qui suit le numéro. |
| E | embedded | letters | Sleman | Daerah Istimewa Yogyakarta | oui | Caractère de série associé au préfixe AB. Désigne le district et se trouve au début de la série qui suit le numéro. |
| F | embedded | letters | Kota Yogyakarta | Daerah Istimewa Yogyakarta | oui | Caractère de série associé au préfixe AB. Désigne le district et se trouve au début de la série qui suit le numéro. |
| G | embedded | letters | Bantul | Daerah Istimewa Yogyakarta | oui | Caractère de série associé au préfixe AB. Désigne le district et se trouve au début de la série qui suit le numéro. |
| H | embedded | letters | Kota Yogyakarta | Daerah Istimewa Yogyakarta | oui | Caractère de série associé au préfixe AB. Désigne le district et se trouve au début de la série qui suit le numéro. |
| I | embedded | letters | Kota Yogyakarta | Daerah Istimewa Yogyakarta | oui | Caractère de série associé au préfixe AB. Désigne le district et se trouve au début de la série qui suit le numéro. |
| J | embedded | letters | Bantul | Daerah Istimewa Yogyakarta | oui | Caractère de série associé au préfixe AB. Désigne le district et se trouve au début de la série qui suit le numéro. |
| K | embedded | letters | Bantul | Daerah Istimewa Yogyakarta | oui | Caractère de série associé au préfixe AB. Désigne le district et se trouve au début de la série qui suit le numéro. |
| L | embedded | letters | Kulon Progo | Daerah Istimewa Yogyakarta | oui | Caractère de série associé au préfixe AB. Désigne le district et se trouve au début de la série qui suit le numéro. |
| M | embedded | letters | Gunungkidul | Daerah Istimewa Yogyakarta | oui | Caractère de série associé au préfixe AB. Désigne le district et se trouve au début de la série qui suit le numéro. |
| N | embedded | letters | Sleman | Daerah Istimewa Yogyakarta | oui | Caractère de série associé au préfixe AB. Désigne le district et se trouve au début de la série qui suit le numéro. |
| O | embedded | letters | Kulon Progo | Daerah Istimewa Yogyakarta | oui | Caractère de série associé au préfixe AB. Désigne le district et se trouve au début de la série qui suit le numéro. |
| P | embedded | letters | Kulon Progo | Daerah Istimewa Yogyakarta | oui | Caractère de série associé au préfixe AB. Désigne le district et se trouve au début de la série qui suit le numéro. |
| Q | embedded | letters | Sleman | Daerah Istimewa Yogyakarta | oui | Caractère de série associé au préfixe AB. Désigne le district et se trouve au début de la série qui suit le numéro. |
| R | embedded | letters | Gunungkidul | Daerah Istimewa Yogyakarta | oui | Caractère de série associé au préfixe AB. Désigne le district et se trouve au début de la série qui suit le numéro. |
| S | embedded | letters | Kota Yogyakarta | Daerah Istimewa Yogyakarta | oui | Caractère de série associé au préfixe AB. Désigne le district et se trouve au début de la série qui suit le numéro. Attesté dans le tableau uniquement pour les motos. |
| T | embedded | letters | Bantul | Daerah Istimewa Yogyakarta | oui | Caractère de série associé au préfixe AB. Désigne le district et se trouve au début de la série qui suit le numéro. Attesté dans le tableau uniquement pour les motos. |
| U | embedded | letters | Sleman | Daerah Istimewa Yogyakarta | oui | Caractère de série associé au préfixe AB. Désigne le district et se trouve au début de la série qui suit le numéro. |
| V | embedded | letters | Kulon Progo | Daerah Istimewa Yogyakarta | oui | Caractère de série associé au préfixe AB. Désigne le district et se trouve au début de la série qui suit le numéro. Attesté dans le tableau uniquement pour les motos. |
| W | embedded | letters | Gunungkidul | Daerah Istimewa Yogyakarta | oui | Caractère de série associé au préfixe AB. Désigne le district et se trouve au début de la série qui suit le numéro. |
| X | embedded | letters | Sleman | Daerah Istimewa Yogyakarta | oui | Caractère de série associé au préfixe AB. Désigne le district et se trouve au début de la série qui suit le numéro. Attesté dans le tableau uniquement pour les motos. |
| Y | embedded | letters | Sleman | Daerah Istimewa Yogyakarta | oui | Caractère de série associé au préfixe AB. Désigne le district et se trouve au début de la série qui suit le numéro. Attesté dans le tableau uniquement pour les motos. |
| Z | embedded | letters | Sleman | Daerah Istimewa Yogyakarta | oui | Caractère de série associé au préfixe AB. Désigne le district et se trouve au début de la série qui suit le numéro. Attesté dans le tableau uniquement pour les motos. |
| A | suffix | letters | Kota Surakarta | Jawa Tengah | oui | Caractère de série associé au préfixe AD. Désigne le district et se trouve à la fin de la série. |
| B | suffix | letters | Sukoharjo | Jawa Tengah | oui | Caractère de série associé au préfixe AD. Désigne le district et se trouve à la fin de la série. |
| C | suffix | letters | Klaten | Jawa Tengah | oui | Caractère de série associé au préfixe AD. Désigne le district et se trouve à la fin de la série. |
| D | suffix | letters | Boyolali | Jawa Tengah | oui | Caractère de série associé au préfixe AD. Désigne le district et se trouve à la fin de la série. |
| E | suffix | letters | Sragen | Jawa Tengah | oui | Caractère de série associé au préfixe AD. Désigne le district et se trouve à la fin de la série. |
| F | suffix | letters | Karanganyar | Jawa Tengah | oui | Caractère de série associé au préfixe AD. Désigne le district et se trouve à la fin de la série. |
| G | suffix | letters | Wonogiri | Jawa Tengah | oui | Caractère de série associé au préfixe AD. Désigne le district et se trouve à la fin de la série. |
| H | suffix | letters | Kota Surakarta | Jawa Tengah | oui | Caractère de série associé au préfixe AD. Désigne le district et se trouve à la fin de la série. |
| I | suffix | letters | Wonogiri | Jawa Tengah | oui | Caractère de série associé au préfixe AD. Désigne le district et se trouve à la fin de la série. |
| J | suffix | letters | Klaten | Jawa Tengah | oui | Caractère de série associé au préfixe AD. Désigne le district et se trouve à la fin de la série. |
| K | suffix | letters | Sukoharjo | Jawa Tengah | oui | Caractère de série associé au préfixe AD. Désigne le district et se trouve à la fin de la série. |
| L | suffix | letters | Klaten | Jawa Tengah | oui | Caractère de série associé au préfixe AD. Désigne le district et se trouve à la fin de la série. |
| M | suffix | letters | Boyolali | Jawa Tengah | oui | Caractère de série associé au préfixe AD. Désigne le district et se trouve à la fin de la série. |
| N | suffix | letters | Sragen | Jawa Tengah | oui | Caractère de série associé au préfixe AD. Désigne le district et se trouve à la fin de la série. |
| O | suffix | letters | Sukoharjo | Jawa Tengah | oui | Caractère de série associé au préfixe AD. Désigne le district et se trouve à la fin de la série. |
| P | suffix | letters | Karanganyar | Jawa Tengah | oui | Caractère de série associé au préfixe AD. Désigne le district et se trouve à la fin de la série. |
| Q | suffix | letters | Klaten | Jawa Tengah | oui | Caractère de série associé au préfixe AD. Désigne le district et se trouve à la fin de la série. |
| R | suffix | letters | Wonogiri | Jawa Tengah | oui | Caractère de série associé au préfixe AD. Désigne le district et se trouve à la fin de la série. |
| S | suffix | letters | Kota Surakarta | Jawa Tengah | oui | Caractère de série associé au préfixe AD. Désigne le district et se trouve à la fin de la série. |
| T | suffix | letters | Sukoharjo | Jawa Tengah | oui | Caractère de série associé au préfixe AD. Désigne le district et se trouve à la fin de la série. |
| U | suffix | letters | Kota Surakarta | Jawa Tengah | oui | Caractère de série associé au préfixe AD. Désigne le district et se trouve à la fin de la série. |
| V | suffix | letters | Klaten | Jawa Tengah | oui | Caractère de série associé au préfixe AD. Désigne le district et se trouve à la fin de la série. Attesté dans le tableau uniquement pour les motos. |
| W | suffix | letters | Boyolali | Jawa Tengah | oui | Caractère de série associé au préfixe AD. Désigne le district et se trouve à la fin de la série. |
| Y | suffix | letters | Sragen | Jawa Tengah | oui | Caractère de série associé au préfixe AD. Désigne le district et se trouve à la fin de la série. |
| Z | suffix | letters | Karanganyar | Jawa Tengah | oui | Caractère de série associé au préfixe AD. Désigne le district et se trouve à la fin de la série. |
| A | embedded | letters | Kota Madiun | Jawa Timur | oui | Caractère de série associé au préfixe AE. Désigne le district et se trouve au début de la série qui suit le numéro. |
| B | embedded | letters | Kota Madiun | Jawa Timur | oui | Caractère de série associé au préfixe AE. Désigne le district et se trouve au début de la série qui suit le numéro. |
| C | embedded | letters | Kota Madiun | Jawa Timur | oui | Caractère de série associé au préfixe AE. Désigne le district et se trouve au début de la série qui suit le numéro. |
| D | embedded | letters | Kota Madiun | Jawa Timur | oui | Caractère de série associé au préfixe AE. Désigne le district et se trouve au début de la série qui suit le numéro. |
| E | embedded | letters | Kabupaten Madiun | Jawa Timur | oui | Caractère de série associé au préfixe AE. Désigne le district et se trouve au début de la série qui suit le numéro. |
| F | embedded | letters | Kabupaten Madiun | Jawa Timur | oui | Caractère de série associé au préfixe AE. Désigne le district et se trouve au début de la série qui suit le numéro. |
| G | embedded | letters | Kabupaten Madiun | Jawa Timur | oui | Caractère de série associé au préfixe AE. Désigne le district et se trouve au début de la série qui suit le numéro. |
| H | embedded | letters | Kabupaten Madiun | Jawa Timur | oui | Caractère de série associé au préfixe AE. Désigne le district et se trouve au début de la série qui suit le numéro. |
| I | embedded | letters | Kabupaten Madiun | Jawa Timur | oui | Caractère de série associé au préfixe AE. Désigne le district et se trouve au début de la série qui suit le numéro. Attesté dans le tableau uniquement pour les motos. |
| J | embedded | letters | Ngawi | Jawa Timur | oui | Caractère de série associé au préfixe AE. Désigne le district et se trouve au début de la série qui suit le numéro. |
| K | embedded | letters | Ngawi | Jawa Timur | oui | Caractère de série associé au préfixe AE. Désigne le district et se trouve au début de la série qui suit le numéro. |
| L | embedded | letters | Ngawi | Jawa Timur | oui | Caractère de série associé au préfixe AE. Désigne le district et se trouve au début de la série qui suit le numéro. |
| M | embedded | letters | Ngawi | Jawa Timur | oui | Caractère de série associé au préfixe AE. Désigne le district et se trouve au début de la série qui suit le numéro. |
| N | embedded | letters | Magetan | Jawa Timur | oui | Caractère de série associé au préfixe AE. Désigne le district et se trouve au début de la série qui suit le numéro. |
| O | embedded | letters | Magetan | Jawa Timur | oui | Caractère de série associé au préfixe AE. Désigne le district et se trouve au début de la série qui suit le numéro. |
| P | embedded | letters | Magetan | Jawa Timur | oui | Caractère de série associé au préfixe AE. Désigne le district et se trouve au début de la série qui suit le numéro. |
| Q | embedded | letters | Magetan | Jawa Timur | oui | Caractère de série associé au préfixe AE. Désigne le district et se trouve au début de la série qui suit le numéro. |
| R | embedded | letters | Magetan | Jawa Timur | oui | Caractère de série associé au préfixe AE. Désigne le district et se trouve au début de la série qui suit le numéro. Attesté dans le tableau uniquement pour les motos. |
| S | embedded | letters | Ponorogo | Jawa Timur | oui | Caractère de série associé au préfixe AE. Désigne le district et se trouve au début de la série qui suit le numéro. |
| T | embedded | letters | Ponorogo | Jawa Timur | oui | Caractère de série associé au préfixe AE. Désigne le district et se trouve au début de la série qui suit le numéro. |
| U | embedded | letters | Ponorogo | Jawa Timur | oui | Caractère de série associé au préfixe AE. Désigne le district et se trouve au début de la série qui suit le numéro. |
| V | embedded | letters | Ponorogo | Jawa Timur | oui | Caractère de série associé au préfixe AE. Désigne le district et se trouve au début de la série qui suit le numéro. |
| W | embedded | letters | Ponorogo | Jawa Timur | oui | Caractère de série associé au préfixe AE. Désigne le district et se trouve au début de la série qui suit le numéro. Attesté dans le tableau uniquement pour les motos. |
| X | embedded | letters | Pacitan | Jawa Timur | oui | Caractère de série associé au préfixe AE. Désigne le district et se trouve au début de la série qui suit le numéro. |
| Y | embedded | letters | Pacitan | Jawa Timur | oui | Caractère de série associé au préfixe AE. Désigne le district et se trouve au début de la série qui suit le numéro. |
| Z | embedded | letters | Pacitan | Jawa Timur | oui | Caractère de série associé au préfixe AE. Désigne le district et se trouve au début de la série qui suit le numéro. |
| A | embedded | letters | Kota Kediri | Jawa Timur | oui | Caractère de série associé au préfixe AG. Désigne le district et se trouve au début de la série qui suit le numéro. |
| B | embedded | letters | Kota Kediri | Jawa Timur | oui | Caractère de série associé au préfixe AG. Désigne le district et se trouve au début de la série qui suit le numéro. |
| C | embedded | letters | Kota Kediri | Jawa Timur | oui | Caractère de série associé au préfixe AG. Désigne le district et se trouve au début de la série qui suit le numéro. |
| D | embedded | letters | Kota Kediri | Jawa Timur | oui | Caractère de série associé au préfixe AG. Désigne le district et se trouve au début de la série qui suit le numéro. |
| E | embedded | letters | Kabupaten Kediri | Jawa Timur | oui | Caractère de série associé au préfixe AG. Désigne le district et se trouve au début de la série qui suit le numéro. |
| F | embedded | letters | Kabupaten Kediri | Jawa Timur | oui | Caractère de série associé au préfixe AG. Désigne le district et se trouve au début de la série qui suit le numéro. |
| G | embedded | letters | Kabupaten Kediri | Jawa Timur | oui | Caractère de série associé au préfixe AG. Désigne le district et se trouve au début de la série qui suit le numéro. |
| H | embedded | letters | Kabupaten Kediri | Jawa Timur | oui | Caractère de série associé au préfixe AG. Désigne le district et se trouve au début de la série qui suit le numéro. |
| I | embedded | letters | Kabupaten Blitar | Jawa Timur | oui | Caractère de série associé au préfixe AG. Désigne le district et se trouve au début de la série qui suit le numéro. |
| J | embedded | letters | Kabupaten Kediri | Jawa Timur | oui | Caractère de série associé au préfixe AG. Désigne le district et se trouve au début de la série qui suit le numéro. Attesté dans le tableau uniquement pour les motos. |
| L | embedded | letters | Kabupaten Blitar | Jawa Timur | oui | Caractère de série associé au préfixe AG. Désigne le district et se trouve au début de la série qui suit le numéro. |
| M | embedded | letters | Kabupaten Blitar | Jawa Timur | oui | Caractère de série associé au préfixe AG. Désigne le district et se trouve au début de la série qui suit le numéro. |
| N | embedded | letters | Kota Blitar | Jawa Timur | oui | Caractère de série associé au préfixe AG. Désigne le district et se trouve au début de la série qui suit le numéro. |
| P | embedded | letters | Kabupaten Blitar | Jawa Timur | oui | Caractère de série associé au préfixe AG. Désigne le district et se trouve au début de la série qui suit le numéro. Attesté dans le tableau uniquement pour les motos. |
| Q | embedded | letters | Kota Blitar | Jawa Timur | oui | Caractère de série associé au préfixe AG. Désigne le district et se trouve au début de la série qui suit le numéro. |
| R | embedded | letters | Tulungagung | Jawa Timur | oui | Caractère de série associé au préfixe AG. Désigne le district et se trouve au début de la série qui suit le numéro. |
| S | embedded | letters | Tulungagung | Jawa Timur | oui | Caractère de série associé au préfixe AG. Désigne le district et se trouve au début de la série qui suit le numéro. |
| T | embedded | letters | Tulungagung | Jawa Timur | oui | Caractère de série associé au préfixe AG. Désigne le district et se trouve au début de la série qui suit le numéro. |
| U | embedded | letters | Nganjuk | Jawa Timur | oui | Caractère de série associé au préfixe AG. Désigne le district et se trouve au début de la série qui suit le numéro. |
| V | embedded | letters | Nganjuk | Jawa Timur | oui | Caractère de série associé au préfixe AG. Désigne le district et se trouve au début de la série qui suit le numéro. |
| W | embedded | letters | Nganjuk | Jawa Timur | oui | Caractère de série associé au préfixe AG. Désigne le district et se trouve au début de la série qui suit le numéro. |
| X | embedded | letters | Nganjuk | Jawa Timur | oui | Caractère de série associé au préfixe AG. Désigne le district et se trouve au début de la série qui suit le numéro. |
| Y | embedded | letters | Trenggalek | Jawa Timur | oui | Caractère de série associé au préfixe AG. Désigne le district et se trouve au début de la série qui suit le numéro. |
| Z | embedded | letters | Trenggalek | Jawa Timur | oui | Caractère de série associé au préfixe AG. Désigne le district et se trouve au début de la série qui suit le numéro. |
| B | embedded | letters | Jakarta Barat | DKI Jakarta | oui | Caractère de série associé au préfixe B. Désigne le district et se trouve au début de la série qui suit le numéro. |
| C | embedded | letters | Kota Tangerang, Samsat Cikokol | Banten | oui | Caractère de série associé au préfixe B. Désigne le district et se trouve au début de la série qui suit le numéro. District Samsat selon Wikipédia. |
| D | embedded | letters | Jakarta Selatan | DKI Jakarta | oui | Caractère de série associé au préfixe B. Désigne le district et se trouve au début de la série qui suit le numéro. Attesté dans le tableau uniquement pour les voitures particulières. |
| E | embedded | letters | Kota Depok, Samsat Depok I | Jawa Barat | oui | Caractère de série associé au préfixe B. Désigne le district et se trouve au début de la série qui suit le numéro. District Samsat selon Wikipédia. |
| F | embedded | letters | Kabupaten Bekasi | Jawa Barat | oui | Caractère de série associé au préfixe B. Désigne le district et se trouve au début de la série qui suit le numéro. |
| H | embedded | letters | Jakarta Barat | DKI Jakarta | oui | Caractère de série associé au préfixe B. Désigne le district et se trouve au début de la série qui suit le numéro. Attesté dans le tableau uniquement pour les voitures particulières. |
| J | embedded | letters | Kabupaten Tangerang, Samsat Kelapa Dua | Banten | oui | Caractère de série associé au préfixe B. Désigne le district et se trouve au début de la série qui suit le numéro. District Samsat selon Wikipédia. |
| K | embedded | letters | Kota Bekasi | Jawa Barat | oui | Caractère de série associé au préfixe B. Désigne le district et se trouve au début de la série qui suit le numéro. |
| N | embedded | letters | Kota Tangerang Selatan, Samsat Serpong | Banten | oui | Caractère de série associé au préfixe B. Désigne le district et se trouve au début de la série qui suit le numéro. District Samsat selon Wikipédia. |
| P | embedded | letters | Jakarta Pusat | DKI Jakarta | oui | Caractère de série associé au préfixe B. Désigne le district et se trouve au début de la série qui suit le numéro. |
| R | embedded | letters | Jakarta Timur | DKI Jakarta | oui | Caractère de série associé au préfixe B. Désigne le district et se trouve au début de la série qui suit le numéro. |
| S | embedded | letters | Jakarta Selatan | DKI Jakarta | oui | Caractère de série associé au préfixe B. Désigne le district et se trouve au début de la série qui suit le numéro. |
| T | embedded | letters | Jakarta Timur | DKI Jakarta | oui | Caractère de série associé au préfixe B. Désigne le district et se trouve au début de la série qui suit le numéro. |
| U | embedded | letters | Jakarta Utara | DKI Jakarta | oui | Caractère de série associé au préfixe B. Désigne le district et se trouve au début de la série qui suit le numéro. |
| V | embedded | letters | Kota Tangerang, Samsat Ciledug | Banten | oui | Caractère de série associé au préfixe B. Désigne le district et se trouve au début de la série qui suit le numéro. District Samsat selon Wikipédia. |
| W | embedded | letters | Kota Tangerang Selatan, Samsat Ciputat | Banten | oui | Caractère de série associé au préfixe B. Désigne le district et se trouve au début de la série qui suit le numéro. District Samsat selon Wikipédia. |
| Y | embedded | letters | Kabupaten Bekasi | Jawa Barat | oui | Caractère de série associé au préfixe B. Désigne le district et se trouve au début de la série qui suit le numéro. Attesté dans le tableau uniquement pour les motos. |
| Z | embedded | letters | Kota Depok, Samsat Depok II | Jawa Barat | oui | Caractère de série associé au préfixe B. Désigne le district et se trouve au début de la série qui suit le numéro. District Samsat selon Wikipédia. |
| A | embedded | letters | Kota Padang | Sumatera Barat | oui | Caractère de série associé au préfixe BA. Désigne le district et se trouve au début de la série qui suit le numéro. |
| B | embedded | letters | Kota Padang | Sumatera Barat | oui | Caractère de série associé au préfixe BA. Désigne le district et se trouve au début de la série qui suit le numéro. Attesté dans le tableau uniquement pour les motos. |
| C | embedded | letters | Lima Puluh Kota | Sumatera Barat | oui | Caractère de série associé au préfixe BA. Désigne le district et se trouve au début de la série qui suit le numéro. |
| D | embedded | letters | Pasaman | Sumatera Barat | oui | Caractère de série associé au préfixe BA. Désigne le district et se trouve au début de la série qui suit le numéro. |
| E | embedded | letters | Tanah Datar | Sumatera Barat | oui | Caractère de série associé au préfixe BA. Désigne le district et se trouve au début de la série qui suit le numéro. |
| F | embedded | letters | Padang Pariaman | Sumatera Barat | oui | Caractère de série associé au préfixe BA. Désigne le district et se trouve au début de la série qui suit le numéro. |
| G | embedded | letters | Pesisir Selatan | Sumatera Barat | oui | Caractère de série associé au préfixe BA. Désigne le district et se trouve au début de la série qui suit le numéro. |
| H | embedded | letters | Solok | Sumatera Barat | oui | Caractère de série associé au préfixe BA. Désigne le district et se trouve au début de la série qui suit le numéro. |
| I | embedded | letters | Pesisir Selatan | Sumatera Barat | oui | Caractère de série associé au préfixe BA. Désigne le district et se trouve au début de la série qui suit le numéro. |
| J | embedded | letters | Kota Sawahlunto | Sumatera Barat | oui | Caractère de série associé au préfixe BA. Désigne le district et se trouve au début de la série qui suit le numéro. |
| K | embedded | letters | Sijunjung | Sumatera Barat | oui | Caractère de série associé au préfixe BA. Désigne le district et se trouve au début de la série qui suit le numéro. |
| L | embedded | letters | Kota Bukittinggi | Sumatera Barat | oui | Caractère de série associé au préfixe BA. Désigne le district et se trouve au début de la série qui suit le numéro. |
| M | embedded | letters | Kota Payakumbuh | Sumatera Barat | oui | Caractère de série associé au préfixe BA. Désigne le district et se trouve au début de la série qui suit le numéro. |
| N | embedded | letters | Kota Padang Panjang | Sumatera Barat | oui | Caractère de série associé au préfixe BA. Désigne le district et se trouve au début de la série qui suit le numéro. |
| O | embedded | letters | Kota Padang | Sumatera Barat | oui | Caractère de série associé au préfixe BA. Désigne le district et se trouve au début de la série qui suit le numéro. Attesté dans le tableau uniquement pour les motos. |
| P | embedded | letters | Kota Solok | Sumatera Barat | oui | Caractère de série associé au préfixe BA. Désigne le district et se trouve au début de la série qui suit le numéro. |
| Q | embedded | letters | Kota Padang | Sumatera Barat | oui | Caractère de série associé au préfixe BA. Désigne le district et se trouve au début de la série qui suit le numéro. Attesté dans le tableau uniquement pour les motos. |
| S | embedded | letters | Pasaman Barat | Sumatera Barat | oui | Caractère de série associé au préfixe BA. Désigne le district et se trouve au début de la série qui suit le numéro. |
| T | embedded | letters | Agam | Sumatera Barat | oui | Caractère de série associé au préfixe BA. Désigne le district et se trouve au début de la série qui suit le numéro. |
| U | embedded | letters | Kepulauan Mentawai | Sumatera Barat | oui | Caractère de série associé au préfixe BA. Désigne le district et se trouve au début de la série qui suit le numéro. |
| V | embedded | letters | Dharmasraya | Sumatera Barat | oui | Caractère de série associé au préfixe BA. Désigne le district et se trouve au début de la série qui suit le numéro. |
| W | embedded | letters | Kota Pariaman | Sumatera Barat | oui | Caractère de série associé au préfixe BA. Désigne le district et se trouve au début de la série qui suit le numéro. |
| X | embedded | letters | Lima Puluh Kota | Sumatera Barat | oui | Caractère de série associé au préfixe BA. Désigne le district et se trouve au début de la série qui suit le numéro. |
| Y | embedded | letters | Solok Selatan | Sumatera Barat | oui | Caractère de série associé au préfixe BA. Désigne le district et se trouve au début de la série qui suit le numéro. |
| Z | embedded | letters | Agam | Sumatera Barat | oui | Caractère de série associé au préfixe BA. Désigne le district et se trouve au début de la série qui suit le numéro. |
| A | embedded | letters | Kota Sibolga | Sumatera Utara | oui | Caractère de série associé au préfixe BB. Désigne le district et se trouve au début de la série qui suit le numéro. |
| B | embedded | letters | Tapanuli Utara | Sumatera Utara | oui | Caractère de série associé au préfixe BB. Désigne le district et se trouve au début de la série qui suit le numéro. |
| C | embedded | letters | Samosir | Sumatera Utara | oui | Caractère de série associé au préfixe BB. Désigne le district et se trouve au début de la série qui suit le numéro. |
| D | embedded | letters | Humbang Hasundutan | Sumatera Utara | oui | Caractère de série associé au préfixe BB. Désigne le district et se trouve au début de la série qui suit le numéro. |
| E | embedded | letters | Toba | Sumatera Utara | oui | Caractère de série associé au préfixe BB. Désigne le district et se trouve au début de la série qui suit le numéro. |
| F | embedded | letters | Kota Padang Sidempuan | Sumatera Utara | oui | Caractère de série associé au préfixe BB. Désigne le district et se trouve au début de la série qui suit le numéro. |
| G | embedded | letters | Tapanuli Selatan | Sumatera Utara | oui | Caractère de série associé au préfixe BB. Désigne le district et se trouve au début de la série qui suit le numéro. |
| H | embedded | letters | Kota Padang Sidempuan | Sumatera Utara | oui | Caractère de série associé au préfixe BB. Désigne le district et se trouve au début de la série qui suit le numéro. |
| J | embedded | letters | Padang Lawas Utara | Sumatera Utara | oui | Caractère de série associé au préfixe BB. Désigne le district et se trouve au début de la série qui suit le numéro. |
| K | embedded | letters | Padang Lawas | Sumatera Utara | oui | Caractère de série associé au préfixe BB. Désigne le district et se trouve au début de la série qui suit le numéro. |
| L | embedded | letters | Kota Sibolga | Sumatera Utara | oui | Caractère de série associé au préfixe BB. Désigne le district et se trouve au début de la série qui suit le numéro. |
| M | embedded | letters | Tapanuli Tengah | Sumatera Utara | oui | Caractère de série associé au préfixe BB. Désigne le district et se trouve au début de la série qui suit le numéro. |
| N | embedded | letters | Kota Sibolga | Sumatera Utara | oui | Caractère de série associé au préfixe BB. Désigne le district et se trouve au début de la série qui suit le numéro. Attesté dans le tableau uniquement pour les motos. |
| Q | embedded | letters | Nias Utara | Sumatera Utara | oui | Caractère de série associé au préfixe BB. Désigne le district et se trouve au début de la série qui suit le numéro. |
| R | embedded | letters | Mandailing Natal | Sumatera Utara | oui | Caractère de série associé au préfixe BB. Désigne le district et se trouve au début de la série qui suit le numéro. |
| T | embedded | letters | Kota Gunungsitoli | Sumatera Utara | oui | Caractère de série associé au préfixe BB. Désigne le district et se trouve au début de la série qui suit le numéro. |
| U | embedded | letters | Nias Barat | Sumatera Utara | oui | Caractère de série associé au préfixe BB. Désigne le district et se trouve au début de la série qui suit le numéro. |
| V | embedded | letters | Nias | Sumatera Utara | oui | Caractère de série associé au préfixe BB. Désigne le district et se trouve au début de la série qui suit le numéro. |
| W | embedded | letters | Nias Selatan | Sumatera Utara | oui | Caractère de série associé au préfixe BB. Désigne le district et se trouve au début de la série qui suit le numéro. |
| Y | embedded | letters | Dairi | Sumatera Utara | oui | Caractère de série associé au préfixe BB. Désigne le district et se trouve au début de la série qui suit le numéro. |
| Z | embedded | letters | Pakpak Bharat | Sumatera Utara | oui | Caractère de série associé au préfixe BB. Désigne le district et se trouve au début de la série qui suit le numéro. |
| A | embedded | letters | Kota Bengkulu | Bengkulu | oui | Caractère de série associé au préfixe BD. Désigne le district et se trouve au début de la série qui suit le numéro. |
| B | embedded | letters | Bengkulu Selatan | Bengkulu | oui | Caractère de série associé au préfixe BD. Désigne le district et se trouve au début de la série qui suit le numéro. |
| C | embedded | letters | Kota Bengkulu | Bengkulu | oui | Caractère de série associé au préfixe BD. Désigne le district et se trouve au début de la série qui suit le numéro. |
| D | embedded | letters | Bengkulu Utara | Bengkulu | oui | Caractère de série associé au préfixe BD. Désigne le district et se trouve au début de la série qui suit le numéro. |
| E | embedded | letters | Kota Bengkulu | Bengkulu | oui | Caractère de série associé au préfixe BD. Désigne le district et se trouve au début de la série qui suit le numéro. |
| F | embedded | letters | Rejang Lebong | Bengkulu | oui | Caractère de série associé au préfixe BD. Désigne le district et se trouve au début de la série qui suit le numéro. |
| G | embedded | letters | Kepahiang | Bengkulu | oui | Caractère de série associé au préfixe BD. Désigne le district et se trouve au début de la série qui suit le numéro. |
| H | embedded | letters | Lebong | Bengkulu | oui | Caractère de série associé au préfixe BD. Désigne le district et se trouve au début de la série qui suit le numéro. |
| I | embedded | letters | Kota Bengkulu | Bengkulu | oui | Caractère de série associé au préfixe BD. Désigne le district et se trouve au début de la série qui suit le numéro. |
| K | embedded | letters | Rejang Lebong | Bengkulu | oui | Caractère de série associé au préfixe BD. Désigne le district et se trouve au début de la série qui suit le numéro. |
| M | embedded | letters | Bengkulu Selatan | Bengkulu | oui | Caractère de série associé au préfixe BD. Désigne le district et se trouve au début de la série qui suit le numéro. |
| N | embedded | letters | Muko Muko | Bengkulu | oui | Caractère de série associé au préfixe BD. Désigne le district et se trouve au début de la série qui suit le numéro. |
| P | embedded | letters | Seluma | Bengkulu | oui | Caractère de série associé au préfixe BD. Désigne le district et se trouve au début de la série qui suit le numéro. |
| Q | embedded | letters | Bengkulu Utara | Bengkulu | oui | Caractère de série associé au préfixe BD. Désigne le district et se trouve au début de la série qui suit le numéro. |
| R | embedded | letters | Seluma | Bengkulu | oui | Caractère de série associé au préfixe BD. Désigne le district et se trouve au début de la série qui suit le numéro. |
| S | embedded | letters | Bengkulu Utara | Bengkulu | oui | Caractère de série associé au préfixe BD. Désigne le district et se trouve au début de la série qui suit le numéro. |
| T | embedded | letters | Muko Muko | Bengkulu | oui | Caractère de série associé au préfixe BD. Désigne le district et se trouve au début de la série qui suit le numéro. |
| U | embedded | letters | Kota Bengkulu | Bengkulu | oui | Caractère de série associé au préfixe BD. Désigne le district et se trouve au début de la série qui suit le numéro. Attesté dans le tableau uniquement pour les motos. |
| V | embedded | letters | Kota Bengkulu | Bengkulu | oui | Caractère de série associé au préfixe BD. Désigne le district et se trouve au début de la série qui suit le numéro. Attesté dans le tableau uniquement pour les motos. |
| W | embedded | letters | Kaur | Bengkulu | oui | Caractère de série associé au préfixe BD. Désigne le district et se trouve au début de la série qui suit le numéro. |
| Y | embedded | letters | Bengkulu Tengah | Bengkulu | oui | Caractère de série associé au préfixe BD. Désigne le district et se trouve au début de la série qui suit le numéro. |
| A | embedded | letters | Kota Bandar Lampung | Lampung | oui | Caractère de série associé au préfixe BE. Désigne le district et se trouve au début de la série qui suit le numéro. |
| B | embedded | letters | Kota Bandar Lampung | Lampung | oui | Caractère de série associé au préfixe BE. Désigne le district et se trouve au début de la série qui suit le numéro. Attesté dans le tableau uniquement pour les motos. |
| C | embedded | letters | Kota Bandar Lampung | Lampung | oui | Caractère de série associé au préfixe BE. Désigne le district et se trouve au début de la série qui suit le numéro. Attesté dans le tableau uniquement pour les motos. |
| D | embedded | letters | Lampung Selatan | Lampung | oui | Caractère de série associé au préfixe BE. Désigne le district et se trouve au début de la série qui suit le numéro. |
| E | embedded | letters | Lampung Selatan | Lampung | oui | Caractère de série associé au préfixe BE. Désigne le district et se trouve au début de la série qui suit le numéro. |
| F | embedded | letters | Kota Metro | Lampung | oui | Caractère de série associé au préfixe BE. Désigne le district et se trouve au début de la série qui suit le numéro. |
| G | embedded | letters | Lampung Tengah | Lampung | oui | Caractère de série associé au préfixe BE. Désigne le district et se trouve au début de la série qui suit le numéro. |
| H | embedded | letters | Lampung Tengah | Lampung | oui | Caractère de série associé au préfixe BE. Désigne le district et se trouve au début de la série qui suit le numéro. |
| I | embedded | letters | Lampung Tengah | Lampung | oui | Caractère de série associé au préfixe BE. Désigne le district et se trouve au début de la série qui suit le numéro. |
| J | embedded | letters | Lampung Utara | Lampung | oui | Caractère de série associé au préfixe BE. Désigne le district et se trouve au début de la série qui suit le numéro. |
| K | embedded | letters | Lampung Utara | Lampung | oui | Caractère de série associé au préfixe BE. Désigne le district et se trouve au début de la série qui suit le numéro. |
| L | embedded | letters | Mesuji | Lampung | oui | Caractère de série associé au préfixe BE. Désigne le district et se trouve au début de la série qui suit le numéro. |
| M | embedded | letters | Lampung Barat | Lampung | oui | Caractère de série associé au préfixe BE. Désigne le district et se trouve au début de la série qui suit le numéro. |
| N | embedded | letters | Lampung Timur | Lampung | oui | Caractère de série associé au préfixe BE. Désigne le district et se trouve au début de la série qui suit le numéro. |
| O | embedded | letters | Lampung Selatan | Lampung | oui | Caractère de série associé au préfixe BE. Désigne le district et se trouve au début de la série qui suit le numéro. |
| P | embedded | letters | Lampung Timur | Lampung | oui | Caractère de série associé au préfixe BE. Désigne le district et se trouve au début de la série qui suit le numéro. |
| Q | embedded | letters | Tulang Bawang Barat | Lampung | oui | Caractère de série associé au préfixe BE. Désigne le district et se trouve au début de la série qui suit le numéro. |
| R | embedded | letters | Pesawaran | Lampung | oui | Caractère de série associé au préfixe BE. Désigne le district et se trouve au début de la série qui suit le numéro. |
| S | embedded | letters | Tulang Bawang | Lampung | oui | Caractère de série associé au préfixe BE. Désigne le district et se trouve au début de la série qui suit le numéro. |
| T | embedded | letters | Tulang Bawang | Lampung | oui | Caractère de série associé au préfixe BE. Désigne le district et se trouve au début de la série qui suit le numéro. |
| U | embedded | letters | Pringsewu | Lampung | oui | Caractère de série associé au préfixe BE. Désigne le district et se trouve au début de la série qui suit le numéro. |
| V | embedded | letters | Tanggamus | Lampung | oui | Caractère de série associé au préfixe BE. Désigne le district et se trouve au début de la série qui suit le numéro. |
| W | embedded | letters | Way Kanan | Lampung | oui | Caractère de série associé au préfixe BE. Désigne le district et se trouve au début de la série qui suit le numéro. |
| X | embedded | letters | Pesisir Barat | Lampung | oui | Caractère de série associé au préfixe BE. Désigne le district et se trouve au début de la série qui suit le numéro. |
| Z | embedded | letters | Tanggamus | Lampung | oui | Caractère de série associé au préfixe BE. Désigne le district et se trouve au début de la série qui suit le numéro. |
| A | embedded | letters | Kota Palembang | Sumatera Selatan | oui | Caractère de série associé au préfixe BG. Désigne le district et se trouve au début de la série qui suit le numéro. |
| B | embedded | letters | Musi Banyuasin | Sumatera Selatan | oui | Caractère de série associé au préfixe BG. Désigne le district et se trouve au début de la série qui suit le numéro. |
| C | embedded | letters | Kota Prabumulih | Sumatera Selatan | oui | Caractère de série associé au préfixe BG. Désigne le district et se trouve au début de la série qui suit le numéro. |
| D | embedded | letters | Muara Enim | Sumatera Selatan | oui | Caractère de série associé au préfixe BG. Désigne le district et se trouve au début de la série qui suit le numéro. |
| E | embedded | letters | Lahat | Sumatera Selatan | oui | Caractère de série associé au préfixe BG. Désigne le district et se trouve au début de la série qui suit le numéro. |
| F | embedded | letters | Ogan Komering Ulu | Sumatera Selatan | oui | Caractère de série associé au préfixe BG. Désigne le district et se trouve au début de la série qui suit le numéro. |
| G | embedded | letters | Musi Rawas | Sumatera Selatan | oui | Caractère de série associé au préfixe BG. Désigne le district et se trouve au début de la série qui suit le numéro. |
| H | embedded | letters | Kota Lubuk Linggau | Sumatera Selatan | oui | Caractère de série associé au préfixe BG. Désigne le district et se trouve au début de la série qui suit le numéro. |
| I | embedded | letters | Kota Palembang | Sumatera Selatan | oui | Caractère de série associé au préfixe BG. Désigne le district et se trouve au début de la série qui suit le numéro. Attesté dans le tableau uniquement pour les motos. |
| J | embedded | letters | Banyuasin | Sumatera Selatan | oui | Caractère de série associé au préfixe BG. Désigne le district et se trouve au début de la série qui suit le numéro. |
| K | embedded | letters | Ogan Komering Ilir | Sumatera Selatan | oui | Caractère de série associé au préfixe BG. Désigne le district et se trouve au début de la série qui suit le numéro. |
| M | embedded | letters | Kota Palembang | Sumatera Selatan | oui | Caractère de série associé au préfixe BG. Désigne le district et se trouve au début de la série qui suit le numéro. Attesté dans le tableau uniquement pour les motos. |
| N | embedded | letters | Kota Palembang | Sumatera Selatan | oui | Caractère de série associé au préfixe BG. Désigne le district et se trouve au début de la série qui suit le numéro. Attesté dans le tableau uniquement pour les motos. |
| O | embedded | letters | Kota Palembang | Sumatera Selatan | oui | Caractère de série associé au préfixe BG. Désigne le district et se trouve au début de la série qui suit le numéro. Attesté dans le tableau uniquement pour les motos. |
| P | embedded | letters | Penukal Abab Lematang Ilir | Sumatera Selatan | oui | Caractère de série associé au préfixe BG. Désigne le district et se trouve au début de la série qui suit le numéro. |
| Q | embedded | letters | Musi Rawas Utara | Sumatera Selatan | oui | Caractère de série associé au préfixe BG. Désigne le district et se trouve au début de la série qui suit le numéro. |
| R | embedded | letters | Kota Palembang | Sumatera Selatan | oui | Caractère de série associé au préfixe BG. Désigne le district et se trouve au début de la série qui suit le numéro. Attesté dans le tableau uniquement pour les motos. |
| S | embedded | letters | Empat Lawang | Sumatera Selatan | oui | Caractère de série associé au préfixe BG. Désigne le district et se trouve au début de la série qui suit le numéro. |
| T | embedded | letters | Ogan Ilir | Sumatera Selatan | oui | Caractère de série associé au préfixe BG. Désigne le district et se trouve au début de la série qui suit le numéro. |
| U | embedded | letters | Kota Palembang | Sumatera Selatan | oui | Caractère de série associé au préfixe BG. Désigne le district et se trouve au début de la série qui suit le numéro. Attesté dans le tableau uniquement pour les motos. |
| V | embedded | letters | Ogan Komering Ulu Selatan | Sumatera Selatan | oui | Caractère de série associé au préfixe BG. Désigne le district et se trouve au début de la série qui suit le numéro. |
| W | embedded | letters | Kota Pagaralam | Sumatera Selatan | oui | Caractère de série associé au préfixe BG. Désigne le district et se trouve au début de la série qui suit le numéro. |
| Y | embedded | letters | Ogan Komering Ulu Timur | Sumatera Selatan | oui | Caractère de série associé au préfixe BG. Désigne le district et se trouve au début de la série qui suit le numéro. |
| Z | embedded | letters | Kota Palembang | Sumatera Selatan | oui | Caractère de série associé au préfixe BG. Désigne le district et se trouve au début de la série qui suit le numéro. Attesté dans le tableau uniquement pour les motos. |
| A | embedded | letters | Kota Jambi | Jambi | oui | Caractère de série associé au préfixe BH. Désigne le district et se trouve au début de la série qui suit le numéro. |
| B | embedded | letters | Batanghari | Jambi | oui | Caractère de série associé au préfixe BH. Désigne le district et se trouve au début de la série qui suit le numéro. |
| C | embedded | letters | Tebo | Jambi | oui | Caractère de série associé au préfixe BH. Désigne le district et se trouve au début de la série qui suit le numéro. |
| D | embedded | letters | Kerinci | Jambi | oui | Caractère de série associé au préfixe BH. Désigne le district et se trouve au début de la série qui suit le numéro. |
| E | embedded | letters | Tanjung Jabung Barat | Jambi | oui | Caractère de série associé au préfixe BH. Désigne le district et se trouve au début de la série qui suit le numéro. |
| F | embedded | letters | Merangin | Jambi | oui | Caractère de série associé au préfixe BH. Désigne le district et se trouve au début de la série qui suit le numéro. |
| G | embedded | letters | Muaro Jambi | Jambi | oui | Caractère de série associé au préfixe BH. Désigne le district et se trouve au début de la série qui suit le numéro. |
| H | embedded | letters | Kota Jambi | Jambi | oui | Caractère de série associé au préfixe BH. Désigne le district et se trouve au début de la série qui suit le numéro. |
| I | embedded | letters | Muaro Jambi | Jambi | oui | Caractère de série associé au préfixe BH. Désigne le district et se trouve au début de la série qui suit le numéro. |
| J | embedded | letters | Tanjung Jabung Timur | Jambi | oui | Caractère de série associé au préfixe BH. Désigne le district et se trouve au début de la série qui suit le numéro. |
| K | embedded | letters | Bungo | Jambi | oui | Caractère de série associé au préfixe BH. Désigne le district et se trouve au début de la série qui suit le numéro. |
| M | embedded | letters | Kota Jambi | Jambi | oui | Caractère de série associé au préfixe BH. Désigne le district et se trouve au début de la série qui suit le numéro. |
| N | embedded | letters | Kota Jambi | Jambi | oui | Caractère de série associé au préfixe BH. Désigne le district et se trouve au début de la série qui suit le numéro. |
| O | embedded | letters | Tanjung Jabung Barat | Jambi | oui | Caractère de série associé au préfixe BH. Désigne le district et se trouve au début de la série qui suit le numéro. |
| P | embedded | letters | Merangin | Jambi | oui | Caractère de série associé au préfixe BH. Désigne le district et se trouve au début de la série qui suit le numéro. |
| Q | embedded | letters | Sarolangun | Jambi | oui | Caractère de série associé au préfixe BH. Désigne le district et se trouve au début de la série qui suit le numéro. |
| R | embedded | letters | Kota Sungai Penuh | Jambi | oui | Caractère de série associé au préfixe BH. Désigne le district et se trouve au début de la série qui suit le numéro. |
| S | embedded | letters | Sarolangun | Jambi | oui | Caractère de série associé au préfixe BH. Désigne le district et se trouve au début de la série qui suit le numéro. |
| T | embedded | letters | Tanjung Jabung Timur | Jambi | oui | Caractère de série associé au préfixe BH. Désigne le district et se trouve au début de la série qui suit le numéro. |
| U | embedded | letters | Bungo | Jambi | oui | Caractère de série associé au préfixe BH. Désigne le district et se trouve au début de la série qui suit le numéro. |
| V | embedded | letters | Batanghari | Jambi | oui | Caractère de série associé au préfixe BH. Désigne le district et se trouve au début de la série qui suit le numéro. |
| W | embedded | letters | Tebo | Jambi | oui | Caractère de série associé au préfixe BH. Désigne le district et se trouve au début de la série qui suit le numéro. |
| X | embedded | letters | Merangin | Jambi | oui | Caractère de série associé au préfixe BH. Désigne le district et se trouve au début de la série qui suit le numéro. |
| Y | embedded | letters | Kota Jambi | Jambi | oui | Caractère de série associé au préfixe BH. Désigne le district et se trouve au début de la série qui suit le numéro. Attesté dans le tableau uniquement pour les motos. |
| Z | embedded | letters | Kota Jambi | Jambi | oui | Caractère de série associé au préfixe BH. Désigne le district et se trouve au début de la série qui suit le numéro. Attesté dans le tableau uniquement pour les motos. |
| A | embedded | letters | Kota Medan | Sumatera Utara | oui | Caractère de série associé au préfixe BK. Désigne le district et se trouve au début de la série qui suit le numéro. |
| B | embedded | letters | Kota Medan | Sumatera Utara | oui | Caractère de série associé au préfixe BK. Désigne le district et se trouve au début de la série qui suit le numéro. Attesté dans le tableau uniquement pour les motos. |
| C | embedded | letters | Kota Medan | Sumatera Utara | oui | Caractère de série associé au préfixe BK. Désigne le district et se trouve au début de la série qui suit le numéro. Attesté dans le tableau uniquement pour les motos. |
| D | embedded | letters | Kota Medan | Sumatera Utara | oui | Caractère de série associé au préfixe BK. Désigne le district et se trouve au début de la série qui suit le numéro. Attesté dans le tableau uniquement pour les motos. |
| E | embedded | letters | Kota Medan | Sumatera Utara | oui | Caractère de série associé au préfixe BK. Désigne le district et se trouve au début de la série qui suit le numéro. Attesté dans le tableau uniquement pour les motos. |
| F | embedded | letters | Kota Medan | Sumatera Utara | oui | Caractère de série associé au préfixe BK. Désigne le district et se trouve au début de la série qui suit le numéro. Attesté dans le tableau uniquement pour les motos. |
| G | embedded | letters | Kota Medan | Sumatera Utara | oui | Caractère de série associé au préfixe BK. Désigne le district et se trouve au début de la série qui suit le numéro. Attesté dans le tableau uniquement pour les motos. |
| H | embedded | letters | Kota Medan | Sumatera Utara | oui | Caractère de série associé au préfixe BK. Désigne le district et se trouve au début de la série qui suit le numéro. Attesté dans le tableau uniquement pour les motos. |
| I | embedded | letters | Kota Medan | Sumatera Utara | oui | Caractère de série associé au préfixe BK. Désigne le district et se trouve au début de la série qui suit le numéro. Attesté dans le tableau uniquement pour les motos. |
| J | embedded | letters | Labuhanbatu Utara | Sumatera Utara | oui | Caractère de série associé au préfixe BK. Désigne le district et se trouve au début de la série qui suit le numéro. |
| K | embedded | letters | Kota Medan | Sumatera Utara | oui | Caractère de série associé au préfixe BK. Désigne le district et se trouve au début de la série qui suit le numéro. Attesté dans le tableau uniquement pour les motos. |
| L | embedded | letters | Kota Medan | Sumatera Utara | oui | Caractère de série associé au préfixe BK. Désigne le district et se trouve au début de la série qui suit le numéro. |
| M | embedded | letters | Deli Serdang | Sumatera Utara | oui | Caractère de série associé au préfixe BK. Désigne le district et se trouve au début de la série qui suit le numéro. |
| N | embedded | letters | Kota Tebing Tinggi | Sumatera Utara | oui | Caractère de série associé au préfixe BK. Désigne le district et se trouve au début de la série qui suit le numéro. |
| O | embedded | letters | Batubara | Sumatera Utara | oui | Caractère de série associé au préfixe BK. Désigne le district et se trouve au début de la série qui suit le numéro. |
| P | embedded | letters | Langkat | Sumatera Utara | oui | Caractère de série associé au préfixe BK. Désigne le district et se trouve au début de la série qui suit le numéro. |
| Q | embedded | letters | Kota Tanjung Balai | Sumatera Utara | oui | Caractère de série associé au préfixe BK. Désigne le district et se trouve au début de la série qui suit le numéro. |
| R | embedded | letters | Kota Binjai | Sumatera Utara | oui | Caractère de série associé au préfixe BK. Désigne le district et se trouve au début de la série qui suit le numéro. |
| S | embedded | letters | Karo | Sumatera Utara | oui | Caractère de série associé au préfixe BK. Désigne le district et se trouve au début de la série qui suit le numéro. |
| T | embedded | letters | Simalungun | Sumatera Utara | oui | Caractère de série associé au préfixe BK. Désigne le district et se trouve au début de la série qui suit le numéro. |
| U | embedded | letters | Kota Medan | Sumatera Utara | oui | Caractère de série associé au préfixe BK. Désigne le district et se trouve au début de la série qui suit le numéro. Attesté dans le tableau uniquement pour les motos. |
| V | embedded | letters | Asahan | Sumatera Utara | oui | Caractère de série associé au préfixe BK. Désigne le district et se trouve au début de la série qui suit le numéro. |
| W | embedded | letters | Kota Pematang Siantar | Sumatera Utara | oui | Caractère de série associé au préfixe BK. Désigne le district et se trouve au début de la série qui suit le numéro. |
| X | embedded | letters | Serdang Bedagai | Sumatera Utara | oui | Caractère de série associé au préfixe BK. Désigne le district et se trouve au début de la série qui suit le numéro. |
| Y | embedded | letters | Labuhanbatu | Sumatera Utara | oui | Caractère de série associé au préfixe BK. Désigne le district et se trouve au début de la série qui suit le numéro. |
| Z | embedded | letters | Labuhanbatu Selatan | Sumatera Utara | oui | Caractère de série associé au préfixe BK. Désigne le district et se trouve au début de la série qui suit le numéro. |
| A | embedded | letters | Kota Banda Aceh | Aceh | oui | Caractère de série associé au préfixe BL. Désigne le district et se trouve au début de la série qui suit le numéro. |
| B | embedded | letters | Gayo Lues | Aceh | oui | Caractère de série associé au préfixe BL. Désigne le district et se trouve au début de la série qui suit le numéro. |
| C | embedded | letters | Aceh Barat Daya | Aceh | oui | Caractère de série associé au préfixe BL. Désigne le district et se trouve au début de la série qui suit le numéro. |
| D | embedded | letters | Aceh Timur | Aceh | oui | Caractère de série associé au préfixe BL. Désigne le district et se trouve au début de la série qui suit le numéro. |
| E | embedded | letters | Aceh Barat | Aceh | oui | Caractère de série associé au préfixe BL. Désigne le district et se trouve au début de la série qui suit le numéro. |
| F | embedded | letters | Kota Langsa | Aceh | oui | Caractère de série associé au préfixe BL. Désigne le district et se trouve au début de la série qui suit le numéro. |
| G | embedded | letters | Aceh Tengah | Aceh | oui | Caractère de série associé au préfixe BL. Désigne le district et se trouve au début de la série qui suit le numéro. |
| H | embedded | letters | Aceh Tenggara | Aceh | oui | Caractère de série associé au préfixe BL. Désigne le district et se trouve au début de la série qui suit le numéro. |
| I | embedded | letters | Kota Subulussalam | Aceh | oui | Caractère de série associé au préfixe BL. Désigne le district et se trouve au début de la série qui suit le numéro. |
| J | embedded | letters | Kota Banda Aceh | Aceh | oui | Caractère de série associé au préfixe BL. Désigne le district et se trouve au début de la série qui suit le numéro. |
| K | embedded | letters | Aceh Utara | Aceh | oui | Caractère de série associé au préfixe BL. Désigne le district et se trouve au début de la série qui suit le numéro. |
| L | embedded | letters | Aceh Besar | Aceh | oui | Caractère de série associé au préfixe BL. Désigne le district et se trouve au début de la série qui suit le numéro. |
| M | embedded | letters | Kota Sabang | Aceh | oui | Caractère de série associé au préfixe BL. Désigne le district et se trouve au début de la série qui suit le numéro. |
| N | embedded | letters | Kota Lhokseumawe | Aceh | oui | Caractère de série associé au préfixe BL. Désigne le district et se trouve au début de la série qui suit le numéro. |
| O | embedded | letters | Pidie Jaya | Aceh | oui | Caractère de série associé au préfixe BL. Désigne le district et se trouve au début de la série qui suit le numéro. |
| P | embedded | letters | Pidie | Aceh | oui | Caractère de série associé au préfixe BL. Désigne le district et se trouve au début de la série qui suit le numéro. |
| Q | embedded | letters | Aceh Utara | Aceh | oui | Caractère de série associé au préfixe BL. Désigne le district et se trouve au début de la série qui suit le numéro. |
| R | embedded | letters | Aceh Singkil | Aceh | oui | Caractère de série associé au préfixe BL. Désigne le district et se trouve au début de la série qui suit le numéro. |
| S | embedded | letters | Simeulue | Aceh | oui | Caractère de série associé au préfixe BL. Désigne le district et se trouve au début de la série qui suit le numéro. |
| T | embedded | letters | Aceh Selatan | Aceh | oui | Caractère de série associé au préfixe BL. Désigne le district et se trouve au début de la série qui suit le numéro. |
| U | embedded | letters | Aceh Tamiang | Aceh | oui | Caractère de série associé au préfixe BL. Désigne le district et se trouve au début de la série qui suit le numéro. |
| V | embedded | letters | Nagan Raya | Aceh | oui | Caractère de série associé au préfixe BL. Désigne le district et se trouve au début de la série qui suit le numéro. |
| W | embedded | letters | Aceh Jaya | Aceh | oui | Caractère de série associé au préfixe BL. Désigne le district et se trouve au début de la série qui suit le numéro. |
| Y | embedded | letters | Bener Meriah | Aceh | oui | Caractère de série associé au préfixe BL. Désigne le district et se trouve au début de la série qui suit le numéro. |
| Z | embedded | letters | Bireuen | Aceh | oui | Caractère de série associé au préfixe BL. Désigne le district et se trouve au début de la série qui suit le numéro. |
| A | embedded | letters | Kota Pekanbaru | Riau | oui | Caractère de série associé au préfixe BM. Désigne le district et se trouve au début de la série qui suit le numéro. |
| B | embedded | letters | Indragiri Hulu | Riau | oui | Caractère de série associé au préfixe BM. Désigne le district et se trouve au début de la série qui suit le numéro. |
| C | embedded | letters | Pelalawan | Riau | oui | Caractère de série associé au préfixe BM. Désigne le district et se trouve au début de la série qui suit le numéro. |
| D | embedded | letters | Bengkalis | Riau | oui | Caractère de série associé au préfixe BM. Désigne le district et se trouve au début de la série qui suit le numéro. |
| E | embedded | letters | Bengkalis | Riau | oui | Caractère de série associé au préfixe BM. Désigne le district et se trouve au début de la série qui suit le numéro. |
| F | embedded | letters | Kampar | Riau | oui | Caractère de série associé au préfixe BM. Désigne le district et se trouve au début de la série qui suit le numéro. |
| G | embedded | letters | Indragiri Hilir | Riau | oui | Caractère de série associé au préfixe BM. Désigne le district et se trouve au début de la série qui suit le numéro. |
| H | embedded | letters | Kota Dumai | Riau | oui | Caractère de série associé au préfixe BM. Désigne le district et se trouve au début de la série qui suit le numéro. |
| I | embedded | letters | Pelalawan | Riau | oui | Caractère de série associé au préfixe BM. Désigne le district et se trouve au début de la série qui suit le numéro. |
| J | embedded | letters | Kota Pekanbaru | Riau | oui | Caractère de série associé au préfixe BM. Désigne le district et se trouve au début de la série qui suit le numéro. Attesté dans le tableau uniquement pour les motos. |
| K | embedded | letters | Kuantan Singingi | Riau | oui | Caractère de série associé au préfixe BM. Désigne le district et se trouve au début de la série qui suit le numéro. |
| L | embedded | letters | Kota Pekanbaru | Riau | oui | Caractère de série associé au préfixe BM. Désigne le district et se trouve au début de la série qui suit le numéro. Attesté dans le tableau uniquement pour les motos. |
| M | embedded | letters | Rokan Hulu | Riau | oui | Caractère de série associé au préfixe BM. Désigne le district et se trouve au début de la série qui suit le numéro. |
| N | embedded | letters | Kota Pekanbaru | Riau | oui | Caractère de série associé au préfixe BM. Désigne le district et se trouve au début de la série qui suit le numéro. Attesté dans le tableau uniquement pour les motos. |
| O | embedded | letters | Kota Pekanbaru | Riau | oui | Caractère de série associé au préfixe BM. Désigne le district et se trouve au début de la série qui suit le numéro. Attesté dans le tableau uniquement pour les motos. |
| P | embedded | letters | Rokan Hilir | Riau | oui | Caractère de série associé au préfixe BM. Désigne le district et se trouve au début de la série qui suit le numéro. |
| Q | embedded | letters | Kota Pekanbaru | Riau | oui | Caractère de série associé au préfixe BM. Désigne le district et se trouve au début de la série qui suit le numéro. Attesté dans le tableau uniquement pour les motos. |
| R | embedded | letters | Kota Dumai | Riau | oui | Caractère de série associé au préfixe BM. Désigne le district et se trouve au début de la série qui suit le numéro. |
| S | embedded | letters | Siak | Riau | oui | Caractère de série associé au préfixe BM. Désigne le district et se trouve au début de la série qui suit le numéro. |
| T | embedded | letters | Kota Pekanbaru | Riau | oui | Caractère de série associé au préfixe BM. Désigne le district et se trouve au début de la série qui suit le numéro. Attesté dans le tableau uniquement pour les motos. |
| U | embedded | letters | Rokan Hulu | Riau | oui | Caractère de série associé au préfixe BM. Désigne le district et se trouve au début de la série qui suit le numéro. |
| V | embedded | letters | Kota Pekanbaru | Riau | oui | Caractère de série associé au préfixe BM. Désigne le district et se trouve au début de la série qui suit le numéro. Attesté dans le tableau uniquement pour les motos. |
| W | embedded | letters | Rokan Hilir | Riau | oui | Caractère de série associé au préfixe BM. Désigne le district et se trouve au début de la série qui suit le numéro. |
| XA | embedded | letters | Kepulauan Meranti | Riau | oui | Caractère de série associé au préfixe BM. Désigne le district et se trouve au début de la série qui suit le numéro. |
| XB | embedded | letters | Kepulauan Meranti | Riau | oui | Caractère de série associé au préfixe BM. Désigne le district et se trouve au début de la série qui suit le numéro. |
| XC | embedded | letters | Kepulauan Meranti | Riau | oui | Caractère de série associé au préfixe BM. Désigne le district et se trouve au début de la série qui suit le numéro. |
| XD | embedded | letters | Kepulauan Meranti | Riau | oui | Caractère de série associé au préfixe BM. Désigne le district et se trouve au début de la série qui suit le numéro. |
| XE | embedded | letters | Kepulauan Meranti | Riau | oui | Caractère de série associé au préfixe BM. Désigne le district et se trouve au début de la série qui suit le numéro. |
| XF | embedded | letters | Kepulauan Meranti | Riau | oui | Caractère de série associé au préfixe BM. Désigne le district et se trouve au début de la série qui suit le numéro. |
| XG | embedded | letters | Kepulauan Meranti | Riau | oui | Caractère de série associé au préfixe BM. Désigne le district et se trouve au début de la série qui suit le numéro. |
| XH | embedded | letters | Kepulauan Meranti | Riau | oui | Caractère de série associé au préfixe BM. Désigne le district et se trouve au début de la série qui suit le numéro. |
| XI | embedded | letters | Kepulauan Meranti | Riau | oui | Caractère de série associé au préfixe BM. Désigne le district et se trouve au début de la série qui suit le numéro. |
| XJ | embedded | letters | Kepulauan Meranti | Riau | oui | Caractère de série associé au préfixe BM. Désigne le district et se trouve au début de la série qui suit le numéro. |
| XK | embedded | letters | Kuantan Singingi | Riau | oui | Caractère de série associé au préfixe BM. Désigne le district et se trouve au début de la série qui suit le numéro. |
| XL | embedded | letters | Kuantan Singingi | Riau | oui | Caractère de série associé au préfixe BM. Désigne le district et se trouve au début de la série qui suit le numéro. |
| XM | embedded | letters | Kuantan Singingi | Riau | oui | Caractère de série associé au préfixe BM. Désigne le district et se trouve au début de la série qui suit le numéro. |
| XN | embedded | letters | Kuantan Singingi | Riau | oui | Caractère de série associé au préfixe BM. Désigne le district et se trouve au début de la série qui suit le numéro. |
| XO | embedded | letters | Kuantan Singingi | Riau | oui | Caractère de série associé au préfixe BM. Désigne le district et se trouve au début de la série qui suit le numéro. |
| XP | embedded | letters | Kuantan Singingi | Riau | oui | Caractère de série associé au préfixe BM. Désigne le district et se trouve au début de la série qui suit le numéro. |
| XQ | embedded | letters | Kuantan Singingi | Riau | oui | Caractère de série associé au préfixe BM. Désigne le district et se trouve au début de la série qui suit le numéro. |
| XR | embedded | letters | Kuantan Singingi | Riau | oui | Caractère de série associé au préfixe BM. Désigne le district et se trouve au début de la série qui suit le numéro. |
| XS | embedded | letters | Kuantan Singingi | Riau | oui | Caractère de série associé au préfixe BM. Désigne le district et se trouve au début de la série qui suit le numéro. |
| XT | embedded | letters | Kuantan Singingi | Riau | oui | Caractère de série associé au préfixe BM. Désigne le district et se trouve au début de la série qui suit le numéro. |
| XU | embedded | letters | Kuantan Singingi | Riau | oui | Caractère de série associé au préfixe BM. Désigne le district et se trouve au début de la série qui suit le numéro. |
| XV | embedded | letters | Kuantan Singingi | Riau | oui | Caractère de série associé au préfixe BM. Désigne le district et se trouve au début de la série qui suit le numéro. |
| XW | embedded | letters | Kuantan Singingi | Riau | oui | Caractère de série associé au préfixe BM. Désigne le district et se trouve au début de la série qui suit le numéro. |
| XX | embedded | letters | Kuantan Singingi | Riau | oui | Caractère de série associé au préfixe BM. Désigne le district et se trouve au début de la série qui suit le numéro. |
| XY | embedded | letters | Kuantan Singingi | Riau | oui | Caractère de série associé au préfixe BM. Désigne le district et se trouve au début de la série qui suit le numéro. |
| XZ | embedded | letters | Kuantan Singingi | Riau | oui | Caractère de série associé au préfixe BM. Désigne le district et se trouve au début de la série qui suit le numéro. |
| Y | embedded | letters | Siak | Riau | oui | Caractère de série associé au préfixe BM. Désigne le district et se trouve au début de la série qui suit le numéro. |
| Z | embedded | letters | Kampar | Riau | oui | Caractère de série associé au préfixe BM. Désigne le district et se trouve au début de la série qui suit le numéro. |
| A | embedded | letters | Kota Pangkal Pinang | Kepulauan Bangka Belitung | oui | Caractère de série associé au préfixe BN. Désigne le district et se trouve au début de la série qui suit le numéro. |
| B | embedded | letters | Bangka | Kepulauan Bangka Belitung | oui | Caractère de série associé au préfixe BN. Désigne le district et se trouve au début de la série qui suit le numéro. |
| C | embedded | letters | Bangka Tengah | Kepulauan Bangka Belitung | oui | Caractère de série associé au préfixe BN. Désigne le district et se trouve au début de la série qui suit le numéro. |
| D | embedded | letters | Bangka Barat | Kepulauan Bangka Belitung | oui | Caractère de série associé au préfixe BN. Désigne le district et se trouve au début de la série qui suit le numéro. |
| E | embedded | letters | Bangka Selatan | Kepulauan Bangka Belitung | oui | Caractère de série associé au préfixe BN. Désigne le district et se trouve au début de la série qui suit le numéro. |
| F | embedded | letters | Belitung | Kepulauan Bangka Belitung | oui | Caractère de série associé au préfixe BN. Désigne le district et se trouve au début de la série qui suit le numéro. |
| G | embedded | letters | Belitung Timur | Kepulauan Bangka Belitung | oui | Caractère de série associé au préfixe BN. Désigne le district et se trouve au début de la série qui suit le numéro. |
| P | embedded | letters | Kota Pangkal Pinang | Kepulauan Bangka Belitung | oui | Caractère de série associé au préfixe BN. Désigne le district et se trouve au début de la série qui suit le numéro. |
| Q | embedded | letters | Bangka | Kepulauan Bangka Belitung | oui | Caractère de série associé au préfixe BN. Désigne le district et se trouve au début de la série qui suit le numéro. |
| R | embedded | letters | Bangka Barat | Kepulauan Bangka Belitung | oui | Caractère de série associé au préfixe BN. Désigne le district et se trouve au début de la série qui suit le numéro. |
| T | embedded | letters | Bangka Tengah | Kepulauan Bangka Belitung | oui | Caractère de série associé au préfixe BN. Désigne le district et se trouve au début de la série qui suit le numéro. |
| V | embedded | letters | Bangka Selatan | Kepulauan Bangka Belitung | oui | Caractère de série associé au préfixe BN. Désigne le district et se trouve au début de la série qui suit le numéro. |
| W | embedded | letters | Belitung | Kepulauan Bangka Belitung | oui | Caractère de série associé au préfixe BN. Désigne le district et se trouve au début de la série qui suit le numéro. |
| X | embedded | letters | Belitung Timur | Kepulauan Bangka Belitung | oui | Caractère de série associé au préfixe BN. Désigne le district et se trouve au début de la série qui suit le numéro. |
| A | embedded | letters | Kota Tanjung Pinang | Kepulauan Riau | oui | Caractère de série associé au préfixe BP. Désigne le district et se trouve au début de la série qui suit le numéro. |
| B | embedded | letters | Bintan | Kepulauan Riau | oui | Caractère de série associé au préfixe BP. Désigne le district et se trouve au début de la série qui suit le numéro. |
| C | embedded | letters | Kota Batam | Kepulauan Riau | oui | Caractère de série associé au préfixe BP. Désigne le district et se trouve au début de la série qui suit le numéro. |
| D | embedded | letters | Kota Batam | Kepulauan Riau | oui | Caractère de série associé au préfixe BP. Désigne le district et se trouve au début de la série qui suit le numéro. |
| E | embedded | letters | Kota Batam | Kepulauan Riau | oui | Caractère de série associé au préfixe BP. Désigne le district et se trouve au début de la série qui suit le numéro. |
| F | embedded | letters | Kota Batam | Kepulauan Riau | oui | Caractère de série associé au préfixe BP. Désigne le district et se trouve au début de la série qui suit le numéro. |
| G | embedded | letters | Kota Batam | Kepulauan Riau | oui | Caractère de série associé au préfixe BP. Désigne le district et se trouve au début de la série qui suit le numéro. Attesté dans le tableau uniquement pour les motos. |
| H | embedded | letters | Kota Batam | Kepulauan Riau | oui | Caractère de série associé au préfixe BP. Désigne le district et se trouve au début de la série qui suit le numéro. Attesté dans le tableau uniquement pour les motos. |
| I | embedded | letters | Kota Batam | Kepulauan Riau | oui | Caractère de série associé au préfixe BP. Désigne le district et se trouve au début de la série qui suit le numéro. Attesté dans le tableau uniquement pour les motos. |
| J | embedded | letters | Kota Batam | Kepulauan Riau | oui | Caractère de série associé au préfixe BP. Désigne le district et se trouve au début de la série qui suit le numéro. Attesté dans le tableau uniquement pour les motos. |
| K | embedded | letters | Karimun | Kepulauan Riau | oui | Caractère de série associé au préfixe BP. Désigne le district et se trouve au début de la série qui suit le numéro. |
| L | embedded | letters | Lingga | Kepulauan Riau | oui | Caractère de série associé au préfixe BP. Désigne le district et se trouve au début de la série qui suit le numéro. |
| M | embedded | letters | Kota Batam | Kepulauan Riau | oui | Caractère de série associé au préfixe BP. Désigne le district et se trouve au début de la série qui suit le numéro. Attesté dans le tableau uniquement pour les motos. |
| N | embedded | letters | Natuna | Kepulauan Riau | oui | Caractère de série associé au préfixe BP. Désigne le district et se trouve au début de la série qui suit le numéro. |
| O | embedded | letters | Kota Batam | Kepulauan Riau | oui | Caractère de série associé au préfixe BP. Désigne le district et se trouve au début de la série qui suit le numéro. Attesté dans le tableau uniquement pour les motos. |
| P | embedded | letters | Kota Tanjung Pinang | Kepulauan Riau | oui | Caractère de série associé au préfixe BP. Désigne le district et se trouve au début de la série qui suit le numéro. Attesté dans le tableau uniquement pour les motos. |
| Q | embedded | letters | Kota Batam | Kepulauan Riau | oui | Caractère de série associé au préfixe BP. Désigne le district et se trouve au début de la série qui suit le numéro. Attesté dans le tableau uniquement pour les motos. |
| R | embedded | letters | Kota Batam | Kepulauan Riau | oui | Caractère de série associé au préfixe BP. Désigne le district et se trouve au début de la série qui suit le numéro. Attesté dans le tableau uniquement pour les motos. |
| S | embedded | letters | Kepulauan Anambas | Kepulauan Riau | oui | Caractère de série associé au préfixe BP. Désigne le district et se trouve au début de la série qui suit le numéro. |
| T | embedded | letters | Kota Tanjung Pinang | Kepulauan Riau | oui | Caractère de série associé au préfixe BP. Désigne le district et se trouve au début de la série qui suit le numéro. |
| U | embedded | letters | Kota Batam | Kepulauan Riau | oui | Caractère de série associé au préfixe BP. Désigne le district et se trouve au début de la série qui suit le numéro. Attesté dans le tableau uniquement pour les motos. |
| V | embedded | letters | Kota Batam | Kepulauan Riau | oui | Caractère de série associé au préfixe BP. Désigne le district et se trouve au début de la série qui suit le numéro. Attesté dans le tableau uniquement pour les motos. |
| W | embedded | letters | Kota Tanjung Pinang | Kepulauan Riau | oui | Caractère de série associé au préfixe BP. Désigne le district et se trouve au début de la série qui suit le numéro. Attesté dans le tableau uniquement pour les motos. |
| X | embedded | letters | Kota Batam | Kepulauan Riau | oui | Caractère de série associé au préfixe BP. Désigne le district et se trouve au début de la série qui suit le numéro. Attesté dans le tableau uniquement pour les motos. |
| B | suffix | letters | Bintan | Kepulauan Riau | oui | Caractère de série associé au préfixe BP. Désigne le district et se trouve à la fin de la série. |
| K | suffix | letters | Karimun | Kepulauan Riau | oui | Caractère de série associé au préfixe BP. Désigne le district et se trouve à la fin de la série. |
| P | suffix | letters | Kota Tanjung Pinang | Kepulauan Riau | oui | Caractère de série associé au préfixe BP. Désigne le district et se trouve à la fin de la série. Attesté dans le tableau uniquement pour les motos. |
| T | suffix | letters | Kota Tanjung Pinang | Kepulauan Riau | oui | Caractère de série associé au préfixe BP. Désigne le district et se trouve à la fin de la série. Attesté dans le tableau uniquement pour les motos. |
| W | suffix | letters | Kota Tanjung Pinang | Kepulauan Riau | oui | Caractère de série associé au préfixe BP. Désigne le district et se trouve à la fin de la série. Attesté dans le tableau uniquement pour les motos. |
| Z | suffix | letters | Kota Batam | Kepulauan Riau | oui | Caractère de série associé au préfixe BP. Désigne le district et se trouve à la fin de la série. Attesté dans le tableau uniquement pour les motos. |
| A | embedded | letters | Kota Bandung | Jawa Barat | oui | Caractère de série associé au préfixe D. Désigne le district et se trouve au début de la série qui suit le numéro. |
| B | embedded | letters | Kota Bandung | Jawa Barat | oui | Caractère de série associé au préfixe D. Désigne le district et se trouve au début de la série qui suit le numéro. Attesté dans le tableau uniquement pour les motos. |
| C | embedded | letters | Kota Bandung | Jawa Barat | oui | Caractère de série associé au préfixe D. Désigne le district et se trouve au début de la série qui suit le numéro. Attesté dans le tableau uniquement pour les motos. |
| D | embedded | letters | Kota Bandung | Jawa Barat | oui | Caractère de série associé au préfixe D. Désigne le district et se trouve au début de la série qui suit le numéro. Attesté dans le tableau uniquement pour les motos. |
| E | embedded | letters | Kota Bandung | Jawa Barat | oui | Caractère de série associé au préfixe D. Désigne le district et se trouve au début de la série qui suit le numéro. Attesté dans le tableau uniquement pour les motos. |
| F | embedded | letters | Kota Bandung | Jawa Barat | oui | Caractère de série associé au préfixe D. Désigne le district et se trouve au début de la série qui suit le numéro. Attesté dans le tableau uniquement pour les motos. |
| G | embedded | letters | Kota Bandung | Jawa Barat | oui | Caractère de série associé au préfixe D. Désigne le district et se trouve au début de la série qui suit le numéro. Attesté dans le tableau uniquement pour les motos. |
| H | embedded | letters | Kota Bandung | Jawa Barat | oui | Caractère de série associé au préfixe D. Désigne le district et se trouve au début de la série qui suit le numéro. Attesté dans le tableau uniquement pour les motos. |
| I | embedded | letters | Kota Bandung | Jawa Barat | oui | Caractère de série associé au préfixe D. Désigne le district et se trouve au début de la série qui suit le numéro. Attesté dans le tableau uniquement pour les motos. |
| J | embedded | letters | Kota Bandung | Jawa Barat | oui | Caractère de série associé au préfixe D. Désigne le district et se trouve au début de la série qui suit le numéro. Attesté dans le tableau uniquement pour les motos. |
| K | embedded | letters | Kota Bandung | Jawa Barat | oui | Caractère de série associé au préfixe D. Désigne le district et se trouve au début de la série qui suit le numéro. Attesté dans le tableau uniquement pour les motos. |
| L | embedded | letters | Kota Bandung | Jawa Barat | oui | Caractère de série associé au préfixe D. Désigne le district et se trouve au début de la série qui suit le numéro. Attesté dans le tableau uniquement pour les motos. |
| M | embedded | letters | Kota Bandung | Jawa Barat | oui | Caractère de série associé au préfixe D. Désigne le district et se trouve au début de la série qui suit le numéro. Attesté dans le tableau uniquement pour les motos. |
| N | embedded | letters | Kota Bandung | Jawa Barat | oui | Caractère de série associé au préfixe D. Désigne le district et se trouve au début de la série qui suit le numéro. Attesté dans le tableau uniquement pour les motos. |
| O | embedded | letters | Kota Bandung | Jawa Barat | oui | Caractère de série associé au préfixe D. Désigne le district et se trouve au début de la série qui suit le numéro. Attesté dans le tableau uniquement pour les motos. |
| P | embedded | letters | Kota Bandung | Jawa Barat | oui | Caractère de série associé au préfixe D. Désigne le district et se trouve au début de la série qui suit le numéro. Attesté dans le tableau uniquement pour les motos. |
| Q | embedded | letters | Kota Bandung | Jawa Barat | oui | Caractère de série associé au préfixe D. Désigne le district et se trouve au début de la série qui suit le numéro. Attesté dans le tableau uniquement pour les motos. |
| R | embedded | letters | Kota Bandung | Jawa Barat | oui | Caractère de série associé au préfixe D. Désigne le district et se trouve au début de la série qui suit le numéro. Attesté dans le tableau uniquement pour les motos. |
| S | embedded | letters | Kota Cimahi | Jawa Barat | oui | Caractère de série associé au préfixe D. Désigne le district et se trouve au début de la série qui suit le numéro. |
| T | embedded | letters | Kota Cimahi | Jawa Barat | oui | Caractère de série associé au préfixe D. Désigne le district et se trouve au début de la série qui suit le numéro. Attesté dans le tableau uniquement pour les motos. |
| U | embedded | letters | Bandung Barat | Jawa Barat | oui | Caractère de série associé au préfixe D. Désigne le district et se trouve au début de la série qui suit le numéro. |
| V | embedded | letters | Kabupaten Bandung | Jawa Barat | oui | Caractère de série associé au préfixe D. Désigne le district et se trouve au début de la série qui suit le numéro. |
| W | embedded | letters | Kabupaten Bandung | Jawa Barat | oui | Caractère de série associé au préfixe D. Désigne le district et se trouve au début de la série qui suit le numéro. Attesté dans le tableau uniquement pour les motos. |
| X | embedded | letters | Bandung Barat | Jawa Barat | oui | Caractère de série associé au préfixe D. Désigne le district et se trouve au début de la série qui suit le numéro. |
| Y | embedded | letters | Kabupaten Bandung | Jawa Barat | oui | Caractère de série associé au préfixe D. Désigne le district et se trouve au début de la série qui suit le numéro. |
| Z | embedded | letters | Kabupaten Bandung | Jawa Barat | oui | Caractère de série associé au préfixe D. Désigne le district et se trouve au début de la série qui suit le numéro. |
| A | embedded | letters | Kota Banjarmasin | Kalimantan Selatan | oui | Caractère de série associé au préfixe DA. Désigne le district et se trouve au début de la série qui suit le numéro. |
| B | embedded | letters | Banjar | Kalimantan Selatan | oui | Caractère de série associé au préfixe DA. Désigne le district et se trouve au début de la série qui suit le numéro. |
| C | embedded | letters | Kota Banjarmasin | Kalimantan Selatan | oui | Caractère de série associé au préfixe DA. Désigne le district et se trouve au début de la série qui suit le numéro. |
| D | embedded | letters | Hulu Sungai Selatan | Kalimantan Selatan | oui | Caractère de série associé au préfixe DA. Désigne le district et se trouve au début de la série qui suit le numéro. |
| E | embedded | letters | Hulu Sungai Tengah | Kalimantan Selatan | oui | Caractère de série associé au préfixe DA. Désigne le district et se trouve au début de la série qui suit le numéro. |
| F | embedded | letters | Hulu Sungai Utara | Kalimantan Selatan | oui | Caractère de série associé au préfixe DA. Désigne le district et se trouve au début de la série qui suit le numéro. |
| G | embedded | letters | Kota Baru | Kalimantan Selatan | oui | Caractère de série associé au préfixe DA. Désigne le district et se trouve au début de la série qui suit le numéro. |
| H | embedded | letters | Tabalong | Kalimantan Selatan | oui | Caractère de série associé au préfixe DA. Désigne le district et se trouve au début de la série qui suit le numéro. |
| I | embedded | letters | Kota Banjarmasin | Kalimantan Selatan | oui | Caractère de série associé au préfixe DA. Désigne le district et se trouve au début de la série qui suit le numéro. |
| J | embedded | letters | Kota Banjarmasin | Kalimantan Selatan | oui | Caractère de série associé au préfixe DA. Désigne le district et se trouve au début de la série qui suit le numéro. |
| K | embedded | letters | Tapin | Kalimantan Selatan | oui | Caractère de série associé au préfixe DA. Désigne le district et se trouve au début de la série qui suit le numéro. |
| L | embedded | letters | Tanah Laut | Kalimantan Selatan | oui | Caractère de série associé au préfixe DA. Désigne le district et se trouve au début de la série qui suit le numéro. |
| M | embedded | letters | Barito Kuala | Kalimantan Selatan | oui | Caractère de série associé au préfixe DA. Désigne le district et se trouve au début de la série qui suit le numéro. |
| N | embedded | letters | Kota Banjarmasin | Kalimantan Selatan | oui | Caractère de série associé au préfixe DA. Désigne le district et se trouve au début de la série qui suit le numéro. |
| O | embedded | letters | Banjar | Kalimantan Selatan | oui | Caractère de série associé au préfixe DA. Désigne le district et se trouve au début de la série qui suit le numéro. |
| P | embedded | letters | Kota Banjarbaru | Kalimantan Selatan | oui | Caractère de série associé au préfixe DA. Désigne le district et se trouve au début de la série qui suit le numéro. |
| Q | embedded | letters | Banjar | Kalimantan Selatan | oui | Caractère de série associé au préfixe DA. Désigne le district et se trouve au début de la série qui suit le numéro. |
| R | embedded | letters | Kota Banjarbaru | Kalimantan Selatan | oui | Caractère de série associé au préfixe DA. Désigne le district et se trouve au début de la série qui suit le numéro. |
| S | embedded | letters | Kota Banjarmasin | Kalimantan Selatan | oui | Caractère de série associé au préfixe DA. Désigne le district et se trouve au début de la série qui suit le numéro. Attesté dans le tableau uniquement pour les motos. |
| U | embedded | letters | Tabalong | Kalimantan Selatan | oui | Caractère de série associé au préfixe DA. Désigne le district et se trouve au début de la série qui suit le numéro. |
| V | embedded | letters | Kota Banjarmasin | Kalimantan Selatan | oui | Caractère de série associé au préfixe DA. Désigne le district et se trouve au début de la série qui suit le numéro. Attesté dans le tableau uniquement pour les motos. |
| W | embedded | letters | Kota Banjarbaru | Kalimantan Selatan | oui | Caractère de série associé au préfixe DA. Désigne le district et se trouve au début de la série qui suit le numéro. |
| Y | embedded | letters | Balangan | Kalimantan Selatan | oui | Caractère de série associé au préfixe DA. Désigne le district et se trouve au début de la série qui suit le numéro. |
| Z | embedded | letters | Tanah Bumbu | Kalimantan Selatan | oui | Caractère de série associé au préfixe DA. Désigne le district et se trouve au début de la série qui suit le numéro. |
| A | embedded | letters | Kota Manado | Sulawesi Utara | oui | Caractère de série associé au préfixe DB. Désigne le district et se trouve au début de la série qui suit le numéro. |
| B | embedded | letters | Minahasa | Sulawesi Utara | oui | Caractère de série associé au préfixe DB. Désigne le district et se trouve au début de la série qui suit le numéro. |
| C | embedded | letters | Kota Bitung | Sulawesi Utara | oui | Caractère de série associé au préfixe DB. Désigne le district et se trouve au début de la série qui suit le numéro. |
| D | embedded | letters | Bolaang Mongondow | Sulawesi Utara | oui | Caractère de série associé au préfixe DB. Désigne le district et se trouve au début de la série qui suit le numéro. |
| E | embedded | letters | Minahasa Selatan | Sulawesi Utara | oui | Caractère de série associé au préfixe DB. Désigne le district et se trouve au début de la série qui suit le numéro. |
| F | embedded | letters | Minahasa Utara | Sulawesi Utara | oui | Caractère de série associé au préfixe DB. Désigne le district et se trouve au début de la série qui suit le numéro. |
| G | embedded | letters | Kota Tomohon | Sulawesi Utara | oui | Caractère de série associé au préfixe DB. Désigne le district et se trouve au début de la série qui suit le numéro. |
| H | embedded | letters | Bolaang Mongondow Utara | Sulawesi Utara | oui | Caractère de série associé au préfixe DB. Désigne le district et se trouve au début de la série qui suit le numéro. |
| J | embedded | letters | Minahasa Tenggara | Sulawesi Utara | oui | Caractère de série associé au préfixe DB. Désigne le district et se trouve au début de la série qui suit le numéro. |
| K | embedded | letters | Kota Kotamobagu | Sulawesi Utara | oui | Caractère de série associé au préfixe DB. Désigne le district et se trouve au début de la série qui suit le numéro. |
| L | embedded | letters | Kota Manado | Sulawesi Utara | oui | Caractère de série associé au préfixe DB. Désigne le district et se trouve au début de la série qui suit le numéro. |
| M | embedded | letters | Kota Manado | Sulawesi Utara | oui | Caractère de série associé au préfixe DB. Désigne le district et se trouve au début de la série qui suit le numéro. |
| N | embedded | letters | Bolaang Mongondow Timur | Sulawesi Utara | oui | Caractère de série associé au préfixe DB. Désigne le district et se trouve au début de la série qui suit le numéro. |
| O | embedded | letters | Kota Bitung | Sulawesi Utara | oui | Caractère de série associé au préfixe DB. Désigne le district et se trouve au début de la série qui suit le numéro. |
| P | embedded | letters | Bolaang Mongondow Selatan | Sulawesi Utara | oui | Caractère de série associé au préfixe DB. Désigne le district et se trouve au début de la série qui suit le numéro. |
| Q | embedded | letters | Minahasa | Sulawesi Utara | oui | Caractère de série associé au préfixe DB. Désigne le district et se trouve au début de la série qui suit le numéro. |
| R | embedded | letters | Kota Manado | Sulawesi Utara | oui | Caractère de série associé au préfixe DB. Désigne le district et se trouve au début de la série qui suit le numéro. |
| T | embedded | letters | Kota Manado | Sulawesi Utara | oui | Caractère de série associé au préfixe DB. Désigne le district et se trouve au début de la série qui suit le numéro. Attesté dans le tableau uniquement pour les motos. |
| V | embedded | letters | Kota Manado | Sulawesi Utara | oui | Caractère de série associé au préfixe DB. Désigne le district et se trouve au début de la série qui suit le numéro. Attesté dans le tableau uniquement pour les motos. |
| W | embedded | letters | Minahasa Utara | Sulawesi Utara | oui | Caractère de série associé au préfixe DB. Désigne le district et se trouve au début de la série qui suit le numéro. |
| A | embedded | letters | Mamuju | Sulawesi Barat | oui | Caractère de série associé au préfixe DC. Désigne le district et se trouve au début de la série qui suit le numéro. |
| B | embedded | letters | Majene | Sulawesi Barat | oui | Caractère de série associé au préfixe DC. Désigne le district et se trouve au début de la série qui suit le numéro. |
| C | embedded | letters | Polewali Mandar | Sulawesi Barat | oui | Caractère de série associé au préfixe DC. Désigne le district et se trouve au début de la série qui suit le numéro. |
| D | embedded | letters | Mamasa | Sulawesi Barat | oui | Caractère de série associé au préfixe DC. Désigne le district et se trouve au début de la série qui suit le numéro. |
| E | embedded | letters | Pasangkayu | Sulawesi Barat | oui | Caractère de série associé au préfixe DC. Désigne le district et se trouve au début de la série qui suit le numéro. |
| F | embedded | letters | Mamuju Tengah | Sulawesi Barat | oui | Caractère de série associé au préfixe DC. Désigne le district et se trouve au début de la série qui suit le numéro. |
| G | embedded | letters | Mamuju | Sulawesi Barat | oui | Caractère de série associé au préfixe DC. Désigne le district et se trouve au début de la série qui suit le numéro. |
| L | embedded | letters | Mamuju | Sulawesi Barat | oui | Caractère de série associé au préfixe DC. Désigne le district et se trouve au début de la série qui suit le numéro. |
| N | embedded | letters | Polewali Mandar | Sulawesi Barat | oui | Caractère de série associé au préfixe DC. Désigne le district et se trouve au début de la série qui suit le numéro. |
| P | embedded | letters | Mamuju | Sulawesi Barat | oui | Caractère de série associé au préfixe DC. Désigne le district et se trouve au début de la série qui suit le numéro. |
| Q | embedded | letters | Majene | Sulawesi Barat | oui | Caractère de série associé au préfixe DC. Désigne le district et se trouve au début de la série qui suit le numéro. |
| X | embedded | letters | Pasangkayu | Sulawesi Barat | oui | Caractère de série associé au préfixe DC. Désigne le district et se trouve au début de la série qui suit le numéro. |
| A | embedded | letters | Kota Makassar | Sulawesi Selatan | oui | Caractère de série associé au préfixe DD. Désigne le district et se trouve au début de la série qui suit le numéro. Attesté dans le tableau uniquement pour les motos. |
| B | embedded | letters | Gowa | Sulawesi Selatan | oui | Caractère de série associé au préfixe DD. Désigne le district et se trouve au début de la série qui suit le numéro. |
| C | embedded | letters | Takalar | Sulawesi Selatan | oui | Caractère de série associé au préfixe DD. Désigne le district et se trouve au début de la série qui suit le numéro. |
| D | embedded | letters | Maros | Sulawesi Selatan | oui | Caractère de série associé au préfixe DD. Désigne le district et se trouve au début de la série qui suit le numéro. |
| E | embedded | letters | Pangkajene dan Kepulauan | Sulawesi Selatan | oui | Caractère de série associé au préfixe DD. Désigne le district et se trouve au début de la série qui suit le numéro. |
| F | embedded | letters | Bantaeng | Sulawesi Selatan | oui | Caractère de série associé au préfixe DD. Désigne le district et se trouve au début de la série qui suit le numéro. |
| G | embedded | letters | Jeneponto | Sulawesi Selatan | oui | Caractère de série associé au préfixe DD. Désigne le district et se trouve au début de la série qui suit le numéro. |
| H | embedded | letters | Bulukumba | Sulawesi Selatan | oui | Caractère de série associé au préfixe DD. Désigne le district et se trouve au début de la série qui suit le numéro. |
| I | embedded | letters | Kota Makassar | Sulawesi Selatan | oui | Caractère de série associé au préfixe DD. Désigne le district et se trouve au début de la série qui suit le numéro. Attesté dans le tableau uniquement pour les motos. |
| J | embedded | letters | Selayar | Sulawesi Selatan | oui | Caractère de série associé au préfixe DD. Désigne le district et se trouve au début de la série qui suit le numéro. |
| K | embedded | letters | Kota Makassar | Sulawesi Selatan | oui | Caractère de série associé au préfixe DD. Désigne le district et se trouve au début de la série qui suit le numéro. Attesté dans le tableau uniquement pour les motos. |
| L | embedded | letters | Gowa | Sulawesi Selatan | oui | Caractère de série associé au préfixe DD. Désigne le district et se trouve au début de la série qui suit le numéro. |
| M | embedded | letters | Kota Makassar | Sulawesi Selatan | oui | Caractère de série associé au préfixe DD. Désigne le district et se trouve au début de la série qui suit le numéro. Attesté dans le tableau uniquement pour les motos. |
| N | embedded | letters | Gowa | Sulawesi Selatan | oui | Caractère de série associé au préfixe DD. Désigne le district et se trouve au début de la série qui suit le numéro. |
| O | embedded | letters | Kota Makassar | Sulawesi Selatan | oui | Caractère de série associé au préfixe DD. Désigne le district et se trouve au début de la série qui suit le numéro. Attesté dans le tableau uniquement pour les motos. |
| P | embedded | letters | Takalar | Sulawesi Selatan | oui | Caractère de série associé au préfixe DD. Désigne le district et se trouve au début de la série qui suit le numéro. |
| Q | embedded | letters | Kota Makassar | Sulawesi Selatan | oui | Caractère de série associé au préfixe DD. Désigne le district et se trouve au début de la série qui suit le numéro. Attesté dans le tableau uniquement pour les motos. |
| R | embedded | letters | Kota Makassar | Sulawesi Selatan | oui | Caractère de série associé au préfixe DD. Désigne le district et se trouve au début de la série qui suit le numéro. Attesté dans le tableau uniquement pour les motos. |
| S | embedded | letters | Kota Makassar | Sulawesi Selatan | oui | Caractère de série associé au préfixe DD. Désigne le district et se trouve au début de la série qui suit le numéro. Attesté dans le tableau uniquement pour les motos. |
| T | embedded | letters | Maros | Sulawesi Selatan | oui | Caractère de série associé au préfixe DD. Désigne le district et se trouve au début de la série qui suit le numéro. |
| U | embedded | letters | Kota Makassar | Sulawesi Selatan | oui | Caractère de série associé au préfixe DD. Désigne le district et se trouve au début de la série qui suit le numéro. Attesté dans le tableau uniquement pour les motos. |
| V | embedded | letters | Kota Makassar | Sulawesi Selatan | oui | Caractère de série associé au préfixe DD. Désigne le district et se trouve au début de la série qui suit le numéro. Attesté dans le tableau uniquement pour les motos. |
| W | embedded | letters | Pangkajene dan Kepulauan | Sulawesi Selatan | oui | Caractère de série associé au préfixe DD. Désigne le district et se trouve au début de la série qui suit le numéro. |
| X | embedded | letters | Kota Makassar | Sulawesi Selatan | oui | Caractère de série associé au préfixe DD. Désigne le district et se trouve au début de la série qui suit le numéro. |
| Y | embedded | letters | Gowa | Sulawesi Selatan | oui | Caractère de série associé au préfixe DD. Désigne le district et se trouve au début de la série qui suit le numéro. |
| Z | embedded | letters | Bulukumba | Sulawesi Selatan | oui | Caractère de série associé au préfixe DD. Désigne le district et se trouve au début de la série qui suit le numéro. |
| A | embedded | letters | Kota Ambon | Maluku | oui | Caractère de série associé au préfixe DE. Désigne le district et se trouve au début de la série qui suit le numéro. |
| B | embedded | letters | Maluku Tengah | Maluku | oui | Caractère de série associé au préfixe DE. Désigne le district et se trouve au début de la série qui suit le numéro. |
| C | embedded | letters | Maluku Tenggara | Maluku | oui | Caractère de série associé au préfixe DE. Désigne le district et se trouve au début de la série qui suit le numéro. |
| D | embedded | letters | Buru | Maluku | oui | Caractère de série associé au préfixe DE. Désigne le district et se trouve au début de la série qui suit le numéro. |
| E | embedded | letters | Kepulauan Tanimbar | Maluku | oui | Caractère de série associé au préfixe DE. Désigne le district et se trouve au début de la série qui suit le numéro. |
| F | embedded | letters | Kepulauan Aru | Maluku | oui | Caractère de série associé au préfixe DE. Désigne le district et se trouve au début de la série qui suit le numéro. |
| G | embedded | letters | Seram Bagian Barat | Maluku | oui | Caractère de série associé au préfixe DE. Désigne le district et se trouve au début de la série qui suit le numéro. |
| H | embedded | letters | Seram Bagian Timur | Maluku | oui | Caractère de série associé au préfixe DE. Désigne le district et se trouve au début de la série qui suit le numéro. |
| I | embedded | letters | Kota Tual | Maluku | oui | Caractère de série associé au préfixe DE. Désigne le district et se trouve au début de la série qui suit le numéro. |
| J | embedded | letters | Maluku Barat Daya | Maluku | oui | Caractère de série associé au préfixe DE. Désigne le district et se trouve au début de la série qui suit le numéro. |
| K | embedded | letters | Buru Selatan | Maluku | oui | Caractère de série associé au préfixe DE. Désigne le district et se trouve au début de la série qui suit le numéro. |
| L | embedded | letters | Kota Ambon | Maluku | oui | Caractère de série associé au préfixe DE. Désigne le district et se trouve au début de la série qui suit le numéro. |
| N | embedded | letters | Kota Ambon | Maluku | oui | Caractère de série associé au préfixe DE. Désigne le district et se trouve au début de la série qui suit le numéro. |
| O | embedded | letters | Seram Bagian Barat | Maluku | oui | Caractère de série associé au préfixe DE. Désigne le district et se trouve au début de la série qui suit le numéro. |
| A | embedded | letters | Kota Ternate | Maluku Utara | oui | Caractère de série associé au préfixe DG. Désigne le district et se trouve au début de la série qui suit le numéro. |
| B | embedded | letters | Kota Tidore Kepulauan | Maluku Utara | oui | Caractère de série associé au préfixe DG. Désigne le district et se trouve au début de la série qui suit le numéro. |
| H | embedded | letters | Pulau Taliabu | Maluku Utara | oui | Caractère de série associé au préfixe DG. Désigne le district et se trouve au début de la série qui suit le numéro. |
| J | embedded | letters | Pulau Morotai | Maluku Utara | oui | Caractère de série associé au préfixe DG. Désigne le district et se trouve au début de la série qui suit le numéro. |
| K | embedded | letters | Kota Ternate | Maluku Utara | oui | Caractère de série associé au préfixe DG. Désigne le district et se trouve au début de la série qui suit le numéro. |
| L | embedded | letters | Kota Tidore Kepulauan | Maluku Utara | oui | Caractère de série associé au préfixe DG. Désigne le district et se trouve au début de la série qui suit le numéro. |
| M | embedded | letters | Halmahera Barat | Maluku Utara | oui | Caractère de série associé au préfixe DG. Désigne le district et se trouve au début de la série qui suit le numéro. |
| N | embedded | letters | Halmahera Utara | Maluku Utara | oui | Caractère de série associé au préfixe DG. Désigne le district et se trouve au début de la série qui suit le numéro. |
| P | embedded | letters | Halmahera Selatan | Maluku Utara | oui | Caractère de série associé au préfixe DG. Désigne le district et se trouve au début de la série qui suit le numéro. |
| Q | embedded | letters | Kota Ternate | Maluku Utara | oui | Caractère de série associé au préfixe DG. Désigne le district et se trouve au début de la série qui suit le numéro. |
| R | embedded | letters | Kepulauan Sula | Maluku Utara | oui | Caractère de série associé au préfixe DG. Désigne le district et se trouve au début de la série qui suit le numéro. |
| S | embedded | letters | Halmahera Tengah | Maluku Utara | oui | Caractère de série associé au préfixe DG. Désigne le district et se trouve au début de la série qui suit le numéro. |
| T | embedded | letters | Halmahera Timur | Maluku Utara | oui | Caractère de série associé au préfixe DG. Désigne le district et se trouve au début de la série qui suit le numéro. |
| A | embedded | letters | Kota Kupang | Nusa Tenggara Timur | oui | Caractère de série associé au préfixe DH. Désigne le district et se trouve au début de la série qui suit le numéro. |
| B | embedded | letters | Kupang | Nusa Tenggara Timur | oui | Caractère de série associé au préfixe DH. Désigne le district et se trouve au début de la série qui suit le numéro. |
| C | embedded | letters | Timor Tengah Selatan | Nusa Tenggara Timur | oui | Caractère de série associé au préfixe DH. Désigne le district et se trouve au début de la série qui suit le numéro. |
| D | embedded | letters | Timor Tengah Utara | Nusa Tenggara Timur | oui | Caractère de série associé au préfixe DH. Désigne le district et se trouve au début de la série qui suit le numéro. |
| E | embedded | letters | Belu | Nusa Tenggara Timur | oui | Caractère de série associé au préfixe DH. Désigne le district et se trouve au début de la série qui suit le numéro. |
| F | embedded | letters | Sabu Raijua | Nusa Tenggara Timur | oui | Caractère de série associé au préfixe DH. Désigne le district et se trouve au début de la série qui suit le numéro. |
| G | embedded | letters | Rote Ndao | Nusa Tenggara Timur | oui | Caractère de série associé au préfixe DH. Désigne le district et se trouve au début de la série qui suit le numéro. |
| H | embedded | letters | Kota Kupang | Nusa Tenggara Timur | oui | Caractère de série associé au préfixe DH. Désigne le district et se trouve au début de la série qui suit le numéro. |
| J | embedded | letters | Malaka | Nusa Tenggara Timur | oui | Caractère de série associé au préfixe DH. Désigne le district et se trouve au début de la série qui suit le numéro. |
| K | embedded | letters | Kota Kupang | Nusa Tenggara Timur | oui | Caractère de série associé au préfixe DH. Désigne le district et se trouve au début de la série qui suit le numéro. |
| L | embedded | letters | Kupang | Nusa Tenggara Timur | oui | Caractère de série associé au préfixe DH. Désigne le district et se trouve au début de la série qui suit le numéro. |
| M | embedded | letters | Timor Tengah Utara | Nusa Tenggara Timur | oui | Caractère de série associé au préfixe DH. Désigne le district et se trouve au début de la série qui suit le numéro. |
| N | embedded | letters | Kupang | Nusa Tenggara Timur | oui | Caractère de série associé au préfixe DH. Désigne le district et se trouve au début de la série qui suit le numéro. |
| T | embedded | letters | Belu | Nusa Tenggara Timur | oui | Caractère de série associé au préfixe DH. Désigne le district et se trouve au début de la série qui suit le numéro. |
| A | embedded | letters | Kota Denpasar | Bali | oui | Caractère de série associé au préfixe DK. Désigne le district et se trouve au début de la série qui suit le numéro. |
| B | embedded | letters | Kota Denpasar | Bali | oui | Caractère de série associé au préfixe DK. Désigne le district et se trouve au début de la série qui suit le numéro. Attesté dans le tableau uniquement pour les motos. |
| C | embedded | letters | Kota Denpasar | Bali | oui | Caractère de série associé au préfixe DK. Désigne le district et se trouve au début de la série qui suit le numéro. Attesté dans le tableau uniquement pour les motos. |
| D | embedded | letters | Kota Denpasar | Bali | oui | Caractère de série associé au préfixe DK. Désigne le district et se trouve au début de la série qui suit le numéro. Attesté dans le tableau uniquement pour les motos. |
| E | embedded | letters | Kota Denpasar | Bali | oui | Caractère de série associé au préfixe DK. Désigne le district et se trouve au début de la série qui suit le numéro. Attesté dans le tableau uniquement pour les motos. |
| F | embedded | letters | Badung | Bali | oui | Caractère de série associé au préfixe DK. Désigne le district et se trouve au début de la série qui suit le numéro. |
| G | embedded | letters | Tabanan | Bali | oui | Caractère de série associé au préfixe DK. Désigne le district et se trouve au début de la série qui suit le numéro. |
| H | embedded | letters | Tabanan | Bali | oui | Caractère de série associé au préfixe DK. Désigne le district et se trouve au début de la série qui suit le numéro. |
| I | embedded | letters | Kota Denpasar | Bali | oui | Caractère de série associé au préfixe DK. Désigne le district et se trouve au début de la série qui suit le numéro. Attesté dans le tableau uniquement pour les motos. |
| J | embedded | letters | Badung | Bali | oui | Caractère de série associé au préfixe DK. Désigne le district et se trouve au début de la série qui suit le numéro. |
| K | embedded | letters | Gianyar | Bali | oui | Caractère de série associé au préfixe DK. Désigne le district et se trouve au début de la série qui suit le numéro. |
| L | embedded | letters | Gianyar | Bali | oui | Caractère de série associé au préfixe DK. Désigne le district et se trouve au début de la série qui suit le numéro. Attesté dans le tableau uniquement pour les motos. |
| M | embedded | letters | Klungkung | Bali | oui | Caractère de série associé au préfixe DK. Désigne le district et se trouve au début de la série qui suit le numéro. |
| N | embedded | letters | Klungkung | Bali | oui | Caractère de série associé au préfixe DK. Désigne le district et se trouve au début de la série qui suit le numéro. |
| O | embedded | letters | Badung | Bali | oui | Caractère de série associé au préfixe DK. Désigne le district et se trouve au début de la série qui suit le numéro. Attesté dans le tableau uniquement pour les motos. |
| P | embedded | letters | Bangli | Bali | oui | Caractère de série associé au préfixe DK. Désigne le district et se trouve au début de la série qui suit le numéro. |
| Q | embedded | letters | Badung | Bali | oui | Caractère de série associé au préfixe DK. Désigne le district et se trouve au début de la série qui suit le numéro. Attesté dans le tableau uniquement pour les motos. |
| R | embedded | letters | Bangli | Bali | oui | Caractère de série associé au préfixe DK. Désigne le district et se trouve au début de la série qui suit le numéro. |
| S | embedded | letters | Karangasem | Bali | oui | Caractère de série associé au préfixe DK. Désigne le district et se trouve au début de la série qui suit le numéro. |
| T | embedded | letters | Karangasem | Bali | oui | Caractère de série associé au préfixe DK. Désigne le district et se trouve au début de la série qui suit le numéro. |
| U | embedded | letters | Buleleng | Bali | oui | Caractère de série associé au préfixe DK. Désigne le district et se trouve au début de la série qui suit le numéro. |
| V | embedded | letters | Buleleng | Bali | oui | Caractère de série associé au préfixe DK. Désigne le district et se trouve au début de la série qui suit le numéro. |
| W | embedded | letters | Jembrana | Bali | oui | Caractère de série associé au préfixe DK. Désigne le district et se trouve au début de la série qui suit le numéro. |
| X | embedded | letters | Kota Denpasar | Bali | oui | Caractère de série associé au préfixe DK. Désigne le district et se trouve au début de la série qui suit le numéro. Attesté dans le tableau uniquement pour les motos. |
| Z | embedded | letters | Jembrana | Bali | oui | Caractère de série associé au préfixe DK. Désigne le district et se trouve au début de la série qui suit le numéro. |
| A | embedded | letters | Kepulauan Sangihe | Sulawesi Utara | oui | Caractère de série associé au préfixe DL. Désigne le district et se trouve au début de la série qui suit le numéro. |
| B | embedded | letters | Kepulauan Talaud | Sulawesi Utara | oui | Caractère de série associé au préfixe DL. Désigne le district et se trouve au début de la série qui suit le numéro. |
| C | embedded | letters | Kepulauan Siau Tagulandang Biaro | Sulawesi Utara | oui | Caractère de série associé au préfixe DL. Désigne le district et se trouve au début de la série qui suit le numéro. |
| A | embedded | letters | Kota Gorontalo | Gorontalo | oui | Caractère de série associé au préfixe DM. Désigne le district et se trouve au début de la série qui suit le numéro. |
| B | embedded | letters | Gorontalo | Gorontalo | oui | Caractère de série associé au préfixe DM. Désigne le district et se trouve au début de la série qui suit le numéro. |
| C | embedded | letters | Boalemo | Gorontalo | oui | Caractère de série associé au préfixe DM. Désigne le district et se trouve au début de la série qui suit le numéro. |
| D | embedded | letters | Pohuwato | Gorontalo | oui | Caractère de série associé au préfixe DM. Désigne le district et se trouve au début de la série qui suit le numéro. |
| E | embedded | letters | Bone Bolango | Gorontalo | oui | Caractère de série associé au préfixe DM. Désigne le district et se trouve au début de la série qui suit le numéro. |
| F | embedded | letters | Gorontalo Utara | Gorontalo | oui | Caractère de série associé au préfixe DM. Désigne le district et se trouve au début de la série qui suit le numéro. |
| H | embedded | letters | Gorontalo | Gorontalo | oui | Caractère de série associé au préfixe DM. Désigne le district et se trouve au début de la série qui suit le numéro. |
| J | embedded | letters | Kota Gorontalo | Gorontalo | oui | Caractère de série associé au préfixe DM. Désigne le district et se trouve au début de la série qui suit le numéro. |
| R | embedded | letters | Kota Gorontalo | Gorontalo | oui | Caractère de série associé au préfixe DM. Désigne le district et se trouve au début de la série qui suit le numéro. |
| S | embedded | letters | Kota Gorontalo | Gorontalo | oui | Caractère de série associé au préfixe DM. Désigne le district et se trouve au début de la série qui suit le numéro. |
| X | embedded | letters | Kota Gorontalo | Gorontalo | oui | Caractère de série associé au préfixe DM. Désigne le district et se trouve au début de la série qui suit le numéro. |
| A | embedded | letters | Kota Palu | Sulawesi Tengah | oui | Caractère de série associé au préfixe DN. Désigne le district et se trouve au début de la série qui suit le numéro. |
| B | embedded | letters | Donggala | Sulawesi Tengah | oui | Caractère de série associé au préfixe DN. Désigne le district et se trouve au début de la série qui suit le numéro. |
| C | embedded | letters | Banggai | Sulawesi Tengah | oui | Caractère de série associé au préfixe DN. Désigne le district et se trouve au début de la série qui suit le numéro. |
| D | embedded | letters | Toli-Toli | Sulawesi Tengah | oui | Caractère de série associé au préfixe DN. Désigne le district et se trouve au début de la série qui suit le numéro. |
| E | embedded | letters | Poso | Sulawesi Tengah | oui | Caractère de série associé au préfixe DN. Désigne le district et se trouve au début de la série qui suit le numéro. |
| F | embedded | letters | Buol | Sulawesi Tengah | oui | Caractère de série associé au préfixe DN. Désigne le district et se trouve au début de la série qui suit le numéro. |
| G | embedded | letters | Morowali | Sulawesi Tengah | oui | Caractère de série associé au préfixe DN. Désigne le district et se trouve au début de la série qui suit le numéro. |
| H | embedded | letters | Banggai Kepulauan | Sulawesi Tengah | oui | Caractère de série associé au préfixe DN. Désigne le district et se trouve au début de la série qui suit le numéro. |
| I | embedded | letters | Kota Palu | Sulawesi Tengah | oui | Caractère de série associé au préfixe DN. Désigne le district et se trouve au début de la série qui suit le numéro. |
| J | embedded | letters | Donggala | Sulawesi Tengah | oui | Caractère de série associé au préfixe DN. Désigne le district et se trouve au début de la série qui suit le numéro. |
| K | embedded | letters | Parigi Moutong | Sulawesi Tengah | oui | Caractère de série associé au préfixe DN. Désigne le district et se trouve au début de la série qui suit le numéro. |
| L | embedded | letters | Tojo Una-Una | Sulawesi Tengah | oui | Caractère de série associé au préfixe DN. Désigne le district et se trouve au début de la série qui suit le numéro. |
| M | embedded | letters | Sigi | Sulawesi Tengah | oui | Caractère de série associé au préfixe DN. Désigne le district et se trouve au début de la série qui suit le numéro. |
| N | embedded | letters | Kota Palu | Sulawesi Tengah | oui | Caractère de série associé au préfixe DN. Désigne le district et se trouve au début de la série qui suit le numéro. |
| P | embedded | letters | Parigi Moutong | Sulawesi Tengah | oui | Caractère de série associé au préfixe DN. Désigne le district et se trouve au début de la série qui suit le numéro. |
| Q | embedded | letters | Banggai Laut | Sulawesi Tengah | oui | Caractère de série associé au préfixe DN. Désigne le district et se trouve au début de la série qui suit le numéro. |
| R | embedded | letters | Banggai | Sulawesi Tengah | oui | Caractère de série associé au préfixe DN. Désigne le district et se trouve au début de la série qui suit le numéro. |
| U | embedded | letters | Morowali Utara | Sulawesi Tengah | oui | Caractère de série associé au préfixe DN. Désigne le district et se trouve au début de la série qui suit le numéro. |
| V | embedded | letters | Kota Palu | Sulawesi Tengah | oui | Caractère de série associé au préfixe DN. Désigne le district et se trouve au début de la série qui suit le numéro. |
| Y | embedded | letters | Kota Palu | Sulawesi Tengah | oui | Caractère de série associé au préfixe DN. Désigne le district et se trouve au début de la série qui suit le numéro. Attesté dans le tableau uniquement pour les motos. |
| A | embedded | letters | Kota Parepare | Sulawesi Selatan | oui | Caractère de série associé au préfixe DP. Désigne le district et se trouve au début de la série qui suit le numéro. |
| B | embedded | letters | Barru | Sulawesi Selatan | oui | Caractère de série associé au préfixe DP. Désigne le district et se trouve au début de la série qui suit le numéro. |
| C | embedded | letters | Sidenreng Rappang | Sulawesi Selatan | oui | Caractère de série associé au préfixe DP. Désigne le district et se trouve au début de la série qui suit le numéro. |
| D | embedded | letters | Pinrang | Sulawesi Selatan | oui | Caractère de série associé au préfixe DP. Désigne le district et se trouve au début de la série qui suit le numéro. |
| E | embedded | letters | Kota Palopo | Sulawesi Selatan | oui | Caractère de série associé au préfixe DP. Désigne le district et se trouve au début de la série qui suit le numéro. |
| F | embedded | letters | Luwu | Sulawesi Selatan | oui | Caractère de série associé au préfixe DP. Désigne le district et se trouve au début de la série qui suit le numéro. |
| G | embedded | letters | Luwu Timur | Sulawesi Selatan | oui | Caractère de série associé au préfixe DP. Désigne le district et se trouve au début de la série qui suit le numéro. |
| H | embedded | letters | Luwu Utara | Sulawesi Selatan | oui | Caractère de série associé au préfixe DP. Désigne le district et se trouve au début de la série qui suit le numéro. |
| J | embedded | letters | Tana Toraja | Sulawesi Selatan | oui | Caractère de série associé au préfixe DP. Désigne le district et se trouve au début de la série qui suit le numéro. |
| K | embedded | letters | Toraja Utara | Sulawesi Selatan | oui | Caractère de série associé au préfixe DP. Désigne le district et se trouve au début de la série qui suit le numéro. |
| L | embedded | letters | Kota Parepare | Sulawesi Selatan | oui | Caractère de série associé au préfixe DP. Désigne le district et se trouve au début de la série qui suit le numéro. |
| M | embedded | letters | Kota Parepare | Sulawesi Selatan | oui | Caractère de série associé au préfixe DP. Désigne le district et se trouve au début de la série qui suit le numéro. |
| N | embedded | letters | Enrekang | Sulawesi Selatan | oui | Caractère de série associé au préfixe DP. Désigne le district et se trouve au début de la série qui suit le numéro. |
| O | embedded | letters | Barru | Sulawesi Selatan | oui | Caractère de série associé au préfixe DP. Désigne le district et se trouve au début de la série qui suit le numéro. |
| P | embedded | letters | Sidenreng Rappang | Sulawesi Selatan | oui | Caractère de série associé au préfixe DP. Désigne le district et se trouve au début de la série qui suit le numéro. |
| Q | embedded | letters | Sidenreng Rappang | Sulawesi Selatan | oui | Caractère de série associé au préfixe DP. Désigne le district et se trouve au début de la série qui suit le numéro. |
| R | embedded | letters | Pinrang | Sulawesi Selatan | oui | Caractère de série associé au préfixe DP. Désigne le district et se trouve au début de la série qui suit le numéro. |
| S | embedded | letters | Pinrang | Sulawesi Selatan | oui | Caractère de série associé au préfixe DP. Désigne le district et se trouve au début de la série qui suit le numéro. |
| T | embedded | letters | Kota Palopo | Sulawesi Selatan | oui | Caractère de série associé au préfixe DP. Désigne le district et se trouve au début de la série qui suit le numéro. |
| U | embedded | letters | Luwu | Sulawesi Selatan | oui | Caractère de série associé au préfixe DP. Désigne le district et se trouve au début de la série qui suit le numéro. |
| V | embedded | letters | Luwu Timur | Sulawesi Selatan | oui | Caractère de série associé au préfixe DP. Désigne le district et se trouve au début de la série qui suit le numéro. |
| W | embedded | letters | Luwu Utara | Sulawesi Selatan | oui | Caractère de série associé au préfixe DP. Désigne le district et se trouve au début de la série qui suit le numéro. |
| X | embedded | letters | Enrekang | Sulawesi Selatan | oui | Caractère de série associé au préfixe DP. Désigne le district et se trouve au début de la série qui suit le numéro. |
| Y | embedded | letters | Tana Toraja | Sulawesi Selatan | oui | Caractère de série associé au préfixe DP. Désigne le district et se trouve au début de la série qui suit le numéro. |
| Z | embedded | letters | Toraja Utara | Sulawesi Selatan | oui | Caractère de série associé au préfixe DP. Désigne le district et se trouve au début de la série qui suit le numéro. |
| A | embedded | letters | Kota Mataram | Nusa Tenggara Barat | oui | Caractère de série associé au préfixe DR. Désigne le district et se trouve au début de la série qui suit le numéro. |
| B | embedded | letters | Kota Mataram | Nusa Tenggara Barat | oui | Caractère de série associé au préfixe DR. Désigne le district et se trouve au début de la série qui suit le numéro. |
| C | embedded | letters | Kota Mataram | Nusa Tenggara Barat | oui | Caractère de série associé au préfixe DR. Désigne le district et se trouve au début de la série qui suit le numéro. |
| E | embedded | letters | Kota Mataram | Nusa Tenggara Barat | oui | Caractère de série associé au préfixe DR. Désigne le district et se trouve au début de la série qui suit le numéro. Attesté dans le tableau uniquement pour les motos. |
| F | embedded | letters | Kota Mataram | Nusa Tenggara Barat | oui | Caractère de série associé au préfixe DR. Désigne le district et se trouve au début de la série qui suit le numéro. Attesté dans le tableau uniquement pour les motos. |
| G | embedded | letters | Lombok Utara | Nusa Tenggara Barat | oui | Caractère de série associé au préfixe DR. Désigne le district et se trouve au début de la série qui suit le numéro. |
| H | embedded | letters | Lombok Barat | Nusa Tenggara Barat | oui | Caractère de série associé au préfixe DR. Désigne le district et se trouve au début de la série qui suit le numéro. |
| J | embedded | letters | Lombok Barat | Nusa Tenggara Barat | oui | Caractère de série associé au préfixe DR. Désigne le district et se trouve au début de la série qui suit le numéro. |
| K | embedded | letters | Lombok Barat | Nusa Tenggara Barat | oui | Caractère de série associé au préfixe DR. Désigne le district et se trouve au début de la série qui suit le numéro. |
| L | embedded | letters | Lombok Timur | Nusa Tenggara Barat | oui | Caractère de série associé au préfixe DR. Désigne le district et se trouve au début de la série qui suit le numéro. |
| M | embedded | letters | Lombok Utara | Nusa Tenggara Barat | oui | Caractère de série associé au préfixe DR. Désigne le district et se trouve au début de la série qui suit le numéro. |
| N | embedded | letters | Kota Mataram | Nusa Tenggara Barat | oui | Caractère de série associé au préfixe DR. Désigne le district et se trouve au début de la série qui suit le numéro. Attesté dans le tableau uniquement pour les motos. |
| O | embedded | letters | Kota Mataram | Nusa Tenggara Barat | oui | Caractère de série associé au préfixe DR. Désigne le district et se trouve au début de la série qui suit le numéro. Attesté dans le tableau uniquement pour les motos. |
| P | embedded | letters | Kota Mataram | Nusa Tenggara Barat | oui | Caractère de série associé au préfixe DR. Désigne le district et se trouve au début de la série qui suit le numéro. Attesté dans le tableau uniquement pour les motos. |
| Q | embedded | letters | Lombok Timur | Nusa Tenggara Barat | oui | Caractère de série associé au préfixe DR. Désigne le district et se trouve au début de la série qui suit le numéro. |
| R | embedded | letters | Kota Mataram | Nusa Tenggara Barat | oui | Caractère de série associé au préfixe DR. Désigne le district et se trouve au début de la série qui suit le numéro. Attesté dans le tableau uniquement pour les motos. |
| S | embedded | letters | Lombok Tengah | Nusa Tenggara Barat | oui | Caractère de série associé au préfixe DR. Désigne le district et se trouve au début de la série qui suit le numéro. |
| T | embedded | letters | Lombok Barat | Nusa Tenggara Barat | oui | Caractère de série associé au préfixe DR. Désigne le district et se trouve au début de la série qui suit le numéro. |
| U | embedded | letters | Lombok Tengah | Nusa Tenggara Barat | oui | Caractère de série associé au préfixe DR. Désigne le district et se trouve au début de la série qui suit le numéro. |
| V | embedded | letters | Lombok Tengah | Nusa Tenggara Barat | oui | Caractère de série associé au préfixe DR. Désigne le district et se trouve au début de la série qui suit le numéro. |
| W | embedded | letters | Lombok Barat | Nusa Tenggara Barat | oui | Caractère de série associé au préfixe DR. Désigne le district et se trouve au début de la série qui suit le numéro. Attesté dans le tableau uniquement pour les motos. |
| X | embedded | letters | Kota Mataram | Nusa Tenggara Barat | oui | Caractère de série associé au préfixe DR. Désigne le district et se trouve au début de la série qui suit le numéro. Attesté dans le tableau uniquement pour les motos. |
| Y | embedded | letters | Lombok Timur | Nusa Tenggara Barat | oui | Caractère de série associé au préfixe DR. Désigne le district et se trouve au début de la série qui suit le numéro. |
| Z | embedded | letters | Lombok Tengah | Nusa Tenggara Barat | oui | Caractère de série associé au préfixe DR. Désigne le district et se trouve au début de la série qui suit le numéro. |
| A | suffix | letters | Konawe | Sulawesi Tenggara | oui | Caractère de série associé au préfixe DT. Désigne le district et se trouve à la fin de la série. |
| B | suffix | letters | Kolaka | Sulawesi Tenggara | oui | Caractère de série associé au préfixe DT. Désigne le district et se trouve à la fin de la série. |
| C | suffix | letters | Buton | Sulawesi Tenggara | oui | Caractère de série associé au préfixe DT. Désigne le district et se trouve à la fin de la série. |
| D | suffix | letters | Muna | Sulawesi Tenggara | oui | Caractère de série associé au préfixe DT. Désigne le district et se trouve à la fin de la série. |
| E | suffix | letters | Kota Kendari | Sulawesi Tenggara | oui | Caractère de série associé au préfixe DT. Désigne le district et se trouve à la fin de la série. |
| F | suffix | letters | Kota Kendari | Sulawesi Tenggara | oui | Caractère de série associé au préfixe DT. Désigne le district et se trouve à la fin de la série. |
| G | suffix | letters | Kota Baubau | Sulawesi Tenggara | oui | Caractère de série associé au préfixe DT. Désigne le district et se trouve à la fin de la série. |
| H | suffix | letters | Konawe Selatan | Sulawesi Tenggara | oui | Caractère de série associé au préfixe DT. Désigne le district et se trouve à la fin de la série. |
| I | suffix | letters | Kota Kendari | Sulawesi Tenggara | oui | Caractère de série associé au préfixe DT. Désigne le district et se trouve à la fin de la série. |
| J | suffix | letters | Kolaka Utara | Sulawesi Tenggara | oui | Caractère de série associé au préfixe DT. Désigne le district et se trouve à la fin de la série. |
| K | suffix | letters | Bombana | Sulawesi Tenggara | oui | Caractère de série associé au préfixe DT. Désigne le district et se trouve à la fin de la série. |
| L | suffix | letters | Wakatobi | Sulawesi Tenggara | oui | Caractère de série associé au préfixe DT. Désigne le district et se trouve à la fin de la série. |
| M | suffix | letters | Konawe Utara | Sulawesi Tenggara | oui | Caractère de série associé au préfixe DT. Désigne le district et se trouve à la fin de la série. |
| N | suffix | letters | Buton Utara | Sulawesi Tenggara | oui | Caractère de série associé au préfixe DT. Désigne le district et se trouve à la fin de la série. |
| O | suffix | letters | Konawe Kepulauan | Sulawesi Tenggara | oui | Caractère de série associé au préfixe DT. Désigne le district et se trouve à la fin de la série. |
| R | suffix | letters | Muna Barat | Sulawesi Tenggara | oui | Caractère de série associé au préfixe DT. Désigne le district et se trouve à la fin de la série. |
| T | suffix | letters | Kolaka Timur | Sulawesi Tenggara | oui | Caractère de série associé au préfixe DT. Désigne le district et se trouve à la fin de la série. |
| W | suffix | letters | Buton Selatan | Sulawesi Tenggara | oui | Caractère de série associé au préfixe DT. Désigne le district et se trouve à la fin de la série. |
| Y | suffix | letters | Buton Tengah | Sulawesi Tenggara | oui | Caractère de série associé au préfixe DT. Désigne le district et se trouve à la fin de la série. |
| A | embedded | letters | Bone | Sulawesi Selatan | oui | Caractère de série associé au préfixe DW. Désigne le district et se trouve au début de la série qui suit le numéro. |
| B | embedded | letters | Wajo | Sulawesi Selatan | oui | Caractère de série associé au préfixe DW. Désigne le district et se trouve au début de la série qui suit le numéro. |
| C | embedded | letters | Soppeng | Sulawesi Selatan | oui | Caractère de série associé au préfixe DW. Désigne le district et se trouve au début de la série qui suit le numéro. |
| D | embedded | letters | Sinjai | Sulawesi Selatan | oui | Caractère de série associé au préfixe DW. Désigne le district et se trouve au début de la série qui suit le numéro. |
| E | embedded | letters | Bone | Sulawesi Selatan | oui | Caractère de série associé au préfixe DW. Désigne le district et se trouve au début de la série qui suit le numéro. |
| F | embedded | letters | Bone | Sulawesi Selatan | oui | Caractère de série associé au préfixe DW. Désigne le district et se trouve au début de la série qui suit le numéro. |
| G | embedded | letters | Bone | Sulawesi Selatan | oui | Caractère de série associé au préfixe DW. Désigne le district et se trouve au début de la série qui suit le numéro. |
| H | embedded | letters | Bone | Sulawesi Selatan | oui | Caractère de série associé au préfixe DW. Désigne le district et se trouve au début de la série qui suit le numéro. Attesté dans le tableau uniquement pour les motos. |
| L | embedded | letters | Wajo | Sulawesi Selatan | oui | Caractère de série associé au préfixe DW. Désigne le district et se trouve au début de la série qui suit le numéro. |
| M | embedded | letters | Wajo | Sulawesi Selatan | oui | Caractère de série associé au préfixe DW. Désigne le district et se trouve au début de la série qui suit le numéro. |
| N | embedded | letters | Wajo | Sulawesi Selatan | oui | Caractère de série associé au préfixe DW. Désigne le district et se trouve au début de la série qui suit le numéro. |
| O | embedded | letters | Wajo | Sulawesi Selatan | oui | Caractère de série associé au préfixe DW. Désigne le district et se trouve au début de la série qui suit le numéro. Attesté dans le tableau uniquement pour les motos. |
| P | embedded | letters | Wajo | Sulawesi Selatan | oui | Caractère de série associé au préfixe DW. Désigne le district et se trouve au début de la série qui suit le numéro. Attesté dans le tableau uniquement pour les motos. |
| Q | embedded | letters | Soppeng | Sulawesi Selatan | oui | Caractère de série associé au préfixe DW. Désigne le district et se trouve au début de la série qui suit le numéro. |
| V | embedded | letters | Sinjai | Sulawesi Selatan | oui | Caractère de série associé au préfixe DW. Désigne le district et se trouve au début de la série qui suit le numéro. |
| Y | embedded | letters | Soppeng | Sulawesi Selatan | oui | Caractère de série associé au préfixe DW. Désigne le district et se trouve au début de la série qui suit le numéro. |
| Z | embedded | letters | Sinjai | Sulawesi Selatan | oui | Caractère de série associé au préfixe DW. Désigne le district et se trouve au début de la série qui suit le numéro. |
| A | embedded | letters | Kota Cirebon | Jawa Barat | oui | Caractère de série associé au préfixe E. Désigne le district et se trouve au début de la série qui suit le numéro. |
| B | embedded | letters | Kota Cirebon | Jawa Barat | oui | Caractère de série associé au préfixe E. Désigne le district et se trouve au début de la série qui suit le numéro. |
| C | embedded | letters | Kota Cirebon | Jawa Barat | oui | Caractère de série associé au préfixe E. Désigne le district et se trouve au début de la série qui suit le numéro. |
| D | embedded | letters | Kota Cirebon | Jawa Barat | oui | Caractère de série associé au préfixe E. Désigne le district et se trouve au début de la série qui suit le numéro. |
| E | embedded | letters | Kota Cirebon | Jawa Barat | oui | Caractère de série associé au préfixe E. Désigne le district et se trouve au début de la série qui suit le numéro. Attesté dans le tableau uniquement pour les motos. |
| F | embedded | letters | Kota Cirebon | Jawa Barat | oui | Caractère de série associé au préfixe E. Désigne le district et se trouve au début de la série qui suit le numéro. Attesté dans le tableau uniquement pour les motos. |
| G | embedded | letters | Kota Cirebon | Jawa Barat | oui | Caractère de série associé au préfixe E. Désigne le district et se trouve au début de la série qui suit le numéro. Attesté dans le tableau uniquement pour les motos. |
| H | embedded | letters | Kabupaten Cirebon | Jawa Barat | oui | Caractère de série associé au préfixe E. Désigne le district et se trouve au début de la série qui suit le numéro. |
| I | embedded | letters | Kabupaten Cirebon | Jawa Barat | oui | Caractère de série associé au préfixe E. Désigne le district et se trouve au début de la série qui suit le numéro. |
| J | embedded | letters | Kabupaten Cirebon | Jawa Barat | oui | Caractère de série associé au préfixe E. Désigne le district et se trouve au début de la série qui suit le numéro. |
| K | embedded | letters | Kabupaten Cirebon | Jawa Barat | oui | Caractère de série associé au préfixe E. Désigne le district et se trouve au début de la série qui suit le numéro. |
| L | embedded | letters | Kabupaten Cirebon | Jawa Barat | oui | Caractère de série associé au préfixe E. Désigne le district et se trouve au début de la série qui suit le numéro. Attesté dans le tableau uniquement pour les motos. |
| M | embedded | letters | Kabupaten Cirebon | Jawa Barat | oui | Caractère de série associé au préfixe E. Désigne le district et se trouve au début de la série qui suit le numéro. Attesté dans le tableau uniquement pour les motos. |
| N | embedded | letters | Kabupaten Cirebon | Jawa Barat | oui | Caractère de série associé au préfixe E. Désigne le district et se trouve au début de la série qui suit le numéro. Attesté dans le tableau uniquement pour les motos. |
| O | embedded | letters | Kabupaten Cirebon | Jawa Barat | oui | Caractère de série associé au préfixe E. Désigne le district et se trouve au début de la série qui suit le numéro. Attesté dans le tableau uniquement pour les motos. |
| P | embedded | letters | Indramayu | Jawa Barat | oui | Caractère de série associé au préfixe E. Désigne le district et se trouve au début de la série qui suit le numéro. |
| Q | embedded | letters | Indramayu | Jawa Barat | oui | Caractère de série associé au préfixe E. Désigne le district et se trouve au début de la série qui suit le numéro. |
| R | embedded | letters | Indramayu | Jawa Barat | oui | Caractère de série associé au préfixe E. Désigne le district et se trouve au début de la série qui suit le numéro. |
| S | embedded | letters | Indramayu | Jawa Barat | oui | Caractère de série associé au préfixe E. Désigne le district et se trouve au début de la série qui suit le numéro. |
| T | embedded | letters | Indramayu | Jawa Barat | oui | Caractère de série associé au préfixe E. Désigne le district et se trouve au début de la série qui suit le numéro. Attesté dans le tableau uniquement pour les motos. |
| U | embedded | letters | Majalengka | Jawa Barat | oui | Caractère de série associé au préfixe E. Désigne le district et se trouve au début de la série qui suit le numéro. |
| V | embedded | letters | Majalengka | Jawa Barat | oui | Caractère de série associé au préfixe E. Désigne le district et se trouve au début de la série qui suit le numéro. |
| W | embedded | letters | Majalengka | Jawa Barat | oui | Caractère de série associé au préfixe E. Désigne le district et se trouve au début de la série qui suit le numéro. |
| X | embedded | letters | Majalengka | Jawa Barat | oui | Caractère de série associé au préfixe E. Désigne le district et se trouve au début de la série qui suit le numéro. |
| Y | embedded | letters | Kuningan | Jawa Barat | oui | Caractère de série associé au préfixe E. Désigne le district et se trouve au début de la série qui suit le numéro. |
| Z | embedded | letters | Kuningan | Jawa Barat | oui | Caractère de série associé au préfixe E. Désigne le district et se trouve au début de la série qui suit le numéro. |
| A | embedded | letters | Sumbawa | Nusa Tenggara Barat | oui | Caractère de série associé au préfixe EA. Désigne le district et se trouve au début de la série qui suit le numéro. |
| C | embedded | letters | Sumbawa | Nusa Tenggara Barat | oui | Caractère de série associé au préfixe EA. Désigne le district et se trouve au début de la série qui suit le numéro. |
| D | embedded | letters | Sumbawa | Nusa Tenggara Barat | oui | Caractère de série associé au préfixe EA. Désigne le district et se trouve au début de la série qui suit le numéro. |
| E | embedded | letters | Sumbawa | Nusa Tenggara Barat | oui | Caractère de série associé au préfixe EA. Désigne le district et se trouve au début de la série qui suit le numéro. |
| F | embedded | letters | Sumbawa | Nusa Tenggara Barat | oui | Caractère de série associé au préfixe EA. Désigne le district et se trouve au début de la série qui suit le numéro. Attesté dans le tableau uniquement pour les motos. |
| H | embedded | letters | Sumbawa Barat | Nusa Tenggara Barat | oui | Caractère de série associé au préfixe EA. Désigne le district et se trouve au début de la série qui suit le numéro. |
| K | embedded | letters | Sumbawa Barat | Nusa Tenggara Barat | oui | Caractère de série associé au préfixe EA. Désigne le district et se trouve au début de la série qui suit le numéro. |
| L | embedded | letters | Kota Bima | Nusa Tenggara Barat | oui | Caractère de série associé au préfixe EA. Désigne le district et se trouve au début de la série qui suit le numéro. |
| M | embedded | letters | Dompu | Nusa Tenggara Barat | oui | Caractère de série associé au préfixe EA. Désigne le district et se trouve au début de la série qui suit le numéro. |
| N | embedded | letters | Dompu | Nusa Tenggara Barat | oui | Caractère de série associé au préfixe EA. Désigne le district et se trouve au début de la série qui suit le numéro. |
| P | embedded | letters | Sumbawa | Nusa Tenggara Barat | oui | Caractère de série associé au préfixe EA. Désigne le district et se trouve au début de la série qui suit le numéro. Attesté dans le tableau uniquement pour les motos. |
| Q | embedded | letters | Dompu | Nusa Tenggara Barat | oui | Caractère de série associé au préfixe EA. Désigne le district et se trouve au début de la série qui suit le numéro. |
| R | embedded | letters | Dompu | Nusa Tenggara Barat | oui | Caractère de série associé au préfixe EA. Désigne le district et se trouve au début de la série qui suit le numéro. |
| S | embedded | letters | Kota Bima | Nusa Tenggara Barat | oui | Caractère de série associé au préfixe EA. Désigne le district et se trouve au début de la série qui suit le numéro. |
| T | embedded | letters | Dompu | Nusa Tenggara Barat | oui | Caractère de série associé au préfixe EA. Désigne le district et se trouve au début de la série qui suit le numéro. Attesté dans le tableau uniquement pour les motos. |
| W | embedded | letters | Bima | Nusa Tenggara Barat | oui | Caractère de série associé au préfixe EA. Désigne le district et se trouve au début de la série qui suit le numéro. |
| X | embedded | letters | Bima | Nusa Tenggara Barat | oui | Caractère de série associé au préfixe EA. Désigne le district et se trouve au début de la série qui suit le numéro. |
| Y | embedded | letters | Bima | Nusa Tenggara Barat | oui | Caractère de série associé au préfixe EA. Désigne le district et se trouve au début de la série qui suit le numéro. |
| Z | embedded | letters | Bima | Nusa Tenggara Barat | oui | Caractère de série associé au préfixe EA. Désigne le district et se trouve au début de la série qui suit le numéro. |
| A | embedded | letters | Ende | Nusa Tenggara Timur | oui | Caractère de série associé au préfixe EB. Désigne le district et se trouve au début de la série qui suit le numéro. |
| B | embedded | letters | Sikka | Nusa Tenggara Timur | oui | Caractère de série associé au préfixe EB. Désigne le district et se trouve au début de la série qui suit le numéro. |
| C | embedded | letters | Flores Timur | Nusa Tenggara Timur | oui | Caractère de série associé au préfixe EB. Désigne le district et se trouve au début de la série qui suit le numéro. |
| D | embedded | letters | Ngada | Nusa Tenggara Timur | oui | Caractère de série associé au préfixe EB. Désigne le district et se trouve au début de la série qui suit le numéro. |
| E | embedded | letters | Manggarai | Nusa Tenggara Timur | oui | Caractère de série associé au préfixe EB. Désigne le district et se trouve au début de la série qui suit le numéro. |
| F | embedded | letters | Lembata | Nusa Tenggara Timur | oui | Caractère de série associé au préfixe EB. Désigne le district et se trouve au début de la série qui suit le numéro. |
| G | embedded | letters | Manggarai Barat | Nusa Tenggara Timur | oui | Caractère de série associé au préfixe EB. Désigne le district et se trouve au début de la série qui suit le numéro. |
| H | embedded | letters | Nagekeo | Nusa Tenggara Timur | oui | Caractère de série associé au préfixe EB. Désigne le district et se trouve au début de la série qui suit le numéro. |
| J | embedded | letters | Alor | Nusa Tenggara Timur | oui | Caractère de série associé au préfixe EB. Désigne le district et se trouve au début de la série qui suit le numéro. |
| K | embedded | letters | Alor | Nusa Tenggara Timur | oui | Caractère de série associé au préfixe EB. Désigne le district et se trouve au début de la série qui suit le numéro. |
| P | embedded | letters | Manggarai Timur | Nusa Tenggara Timur | oui | Caractère de série associé au préfixe EB. Désigne le district et se trouve au début de la série qui suit le numéro. |
| A | embedded | letters | Sumba Timur | Nusa Tenggara Timur | oui | Caractère de série associé au préfixe ED. Désigne le district et se trouve au début de la série qui suit le numéro. |
| B | embedded | letters | Sumba Barat | Nusa Tenggara Timur | oui | Caractère de série associé au préfixe ED. Désigne le district et se trouve au début de la série qui suit le numéro. |
| C | embedded | letters | Sumba Barat Daya | Nusa Tenggara Timur | oui | Caractère de série associé au préfixe ED. Désigne le district et se trouve au début de la série qui suit le numéro. |
| D | embedded | letters | Sumba Tengah | Nusa Tenggara Timur | oui | Caractère de série associé au préfixe ED. Désigne le district et se trouve au début de la série qui suit le numéro. |
| A | embedded | letters | Kota Bogor | Jawa Barat | oui | Caractère de série associé au préfixe F. Désigne le district et se trouve au début de la série qui suit le numéro. |
| B | embedded | letters | Kota Bogor | Jawa Barat | oui | Caractère de série associé au préfixe F. Désigne le district et se trouve au début de la série qui suit le numéro. Attesté dans le tableau uniquement pour les motos. |
| C | embedded | letters | Kota Bogor | Jawa Barat | oui | Caractère de série associé au préfixe F. Désigne le district et se trouve au début de la série qui suit le numéro. Attesté dans le tableau uniquement pour les motos. |
| D | embedded | letters | Kota Bogor | Jawa Barat | oui | Caractère de série associé au préfixe F. Désigne le district et se trouve au début de la série qui suit le numéro. Attesté dans le tableau uniquement pour les motos. |
| E | embedded | letters | Kota Bogor | Jawa Barat | oui | Caractère de série associé au préfixe F. Désigne le district et se trouve au début de la série qui suit le numéro. Attesté dans le tableau uniquement pour les motos. |
| F | embedded | letters | Kabupaten Bogor | Jawa Barat | oui | Caractère de série associé au préfixe F. Désigne le district et se trouve au début de la série qui suit le numéro. |
| G | embedded | letters | Kabupaten Bogor | Jawa Barat | oui | Caractère de série associé au préfixe F. Désigne le district et se trouve au début de la série qui suit le numéro. Attesté dans le tableau uniquement pour les motos. |
| H | embedded | letters | Kabupaten Bogor | Jawa Barat | oui | Caractère de série associé au préfixe F. Désigne le district et se trouve au début de la série qui suit le numéro. Attesté dans le tableau uniquement pour les motos. |
| I | embedded | letters | Kabupaten Bogor | Jawa Barat | oui | Caractère de série associé au préfixe F. Désigne le district et se trouve au début de la série qui suit le numéro. Attesté dans le tableau uniquement pour les motos. |
| J | embedded | letters | Kabupaten Bogor | Jawa Barat | oui | Caractère de série associé au préfixe F. Désigne le district et se trouve au début de la série qui suit le numéro. Attesté dans le tableau uniquement pour les motos. |
| K | embedded | letters | Kabupaten Bogor | Jawa Barat | oui | Caractère de série associé au préfixe F. Désigne le district et se trouve au début de la série qui suit le numéro. Attesté dans le tableau uniquement pour les motos. |
| L | embedded | letters | Kabupaten Bogor | Jawa Barat | oui | Caractère de série associé au préfixe F. Désigne le district et se trouve au début de la série qui suit le numéro. Attesté dans le tableau uniquement pour les motos. |
| M | embedded | letters | Kabupaten Bogor | Jawa Barat | oui | Caractère de série associé au préfixe F. Désigne le district et se trouve au début de la série qui suit le numéro. Attesté dans le tableau uniquement pour les motos. |
| N | embedded | letters | Kabupaten Bogor | Jawa Barat | oui | Caractère de série associé au préfixe F. Désigne le district et se trouve au début de la série qui suit le numéro. Attesté dans le tableau uniquement pour les motos. |
| O | embedded | letters | Kota Sukabumi | Jawa Barat | oui | Caractère de série associé au préfixe F. Désigne le district et se trouve au début de la série qui suit le numéro. |
| P | embedded | letters | Kabupaten Bogor | Jawa Barat | oui | Caractère de série associé au préfixe F. Désigne le district et se trouve au début de la série qui suit le numéro. Attesté dans le tableau uniquement pour les motos. |
| Q | embedded | letters | Kabupaten Sukabumi | Jawa Barat | oui | Caractère de série associé au préfixe F. Désigne le district et se trouve au début de la série qui suit le numéro. |
| R | embedded | letters | Kabupaten Bogor | Jawa Barat | oui | Caractère de série associé au préfixe F. Désigne le district et se trouve au début de la série qui suit le numéro. Attesté dans le tableau uniquement pour les motos. |
| S | embedded | letters | Kota Sukabumi | Jawa Barat | oui | Caractère de série associé au préfixe F. Désigne le district et se trouve au début de la série qui suit le numéro. |
| T | embedded | letters | Kota Sukabumi | Jawa Barat | oui | Caractère de série associé au préfixe F. Désigne le district et se trouve au début de la série qui suit le numéro. |
| U | embedded | letters | Kabupaten Sukabumi | Jawa Barat | oui | Caractère de série associé au préfixe F. Désigne le district et se trouve au début de la série qui suit le numéro. |
| V | embedded | letters | Kabupaten Sukabumi | Jawa Barat | oui | Caractère de série associé au préfixe F. Désigne le district et se trouve au début de la série qui suit le numéro. |
| W | embedded | letters | Cianjur | Jawa Barat | oui | Caractère de série associé au préfixe F. Désigne le district et se trouve au début de la série qui suit le numéro. |
| X | embedded | letters | Cianjur | Jawa Barat | oui | Caractère de série associé au préfixe F. Désigne le district et se trouve au début de la série qui suit le numéro. |
| Y | embedded | letters | Cianjur | Jawa Barat | oui | Caractère de série associé au préfixe F. Désigne le district et se trouve au début de la série qui suit le numéro. |
| Z | embedded | letters | Cianjur | Jawa Barat | oui | Caractère de série associé au préfixe F. Désigne le district et se trouve au début de la série qui suit le numéro. |
| A | suffix | letters | Kota Pekalongan | Jawa Tengah | oui | Caractère de série associé au préfixe G. Désigne le district et se trouve à la fin de la série. |
| B | suffix | letters | Kabupaten Pekalongan | Jawa Tengah | oui | Caractère de série associé au préfixe G. Désigne le district et se trouve à la fin de la série. |
| C | suffix | letters | Batang | Jawa Tengah | oui | Caractère de série associé au préfixe G. Désigne le district et se trouve à la fin de la série. |
| D | suffix | letters | Pemalang | Jawa Tengah | oui | Caractère de série associé au préfixe G. Désigne le district et se trouve à la fin de la série. |
| E | suffix | letters | Kota Tegal | Jawa Tengah | oui | Caractère de série associé au préfixe G. Désigne le district et se trouve à la fin de la série. |
| F | suffix | letters | Kabupaten Tegal | Jawa Tengah | oui | Caractère de série associé au préfixe G. Désigne le district et se trouve à la fin de la série. |
| G | suffix | letters | Brebes | Jawa Tengah | oui | Caractère de série associé au préfixe G. Désigne le district et se trouve à la fin de la série. |
| H | suffix | letters | Kota Pekalongan | Jawa Tengah | oui | Caractère de série associé au préfixe G. Désigne le district et se trouve à la fin de la série. |
| I | suffix | letters | Pemalang | Jawa Tengah | oui | Caractère de série associé au préfixe G. Désigne le district et se trouve à la fin de la série. |
| J | suffix | letters | Brebes | Jawa Tengah | oui | Caractère de série associé au préfixe G. Désigne le district et se trouve à la fin de la série. |
| K | suffix | letters | Kabupaten Pekalongan | Jawa Tengah | oui | Caractère de série associé au préfixe G. Désigne le district et se trouve à la fin de la série. |
| L | suffix | letters | Batang | Jawa Tengah | oui | Caractère de série associé au préfixe G. Désigne le district et se trouve à la fin de la série. |
| M | suffix | letters | Pemalang | Jawa Tengah | oui | Caractère de série associé au préfixe G. Désigne le district et se trouve à la fin de la série. |
| N | suffix | letters | Kota Tegal | Jawa Tengah | oui | Caractère de série associé au préfixe G. Désigne le district et se trouve à la fin de la série. |
| O | suffix | letters | Kabupaten Pekalongan | Jawa Tengah | oui | Caractère de série associé au préfixe G. Désigne le district et se trouve à la fin de la série. |
| P | suffix | letters | Kabupaten Tegal | Jawa Tengah | oui | Caractère de série associé au préfixe G. Désigne le district et se trouve à la fin de la série. |
| Q | suffix | letters | Kabupaten Tegal | Jawa Tengah | oui | Caractère de série associé au préfixe G. Désigne le district et se trouve à la fin de la série. |
| R | suffix | letters | Brebes | Jawa Tengah | oui | Caractère de série associé au préfixe G. Désigne le district et se trouve à la fin de la série. |
| S | suffix | letters | Kota Pekalongan | Jawa Tengah | oui | Caractère de série associé au préfixe G. Désigne le district et se trouve à la fin de la série. |
| T | suffix | letters | Kabupaten Pekalongan | Jawa Tengah | oui | Caractère de série associé au préfixe G. Désigne le district et se trouve à la fin de la série. |
| U | suffix | letters | Brebes | Jawa Tengah | oui | Caractère de série associé au préfixe G. Désigne le district et se trouve à la fin de la série. |
| V | suffix | letters | Batang | Jawa Tengah | oui | Caractère de série associé au préfixe G. Désigne le district et se trouve à la fin de la série. |
| W | suffix | letters | Pemalang | Jawa Tengah | oui | Caractère de série associé au préfixe G. Désigne le district et se trouve à la fin de la série. |
| Y | suffix | letters | Kota Tegal | Jawa Tengah | oui | Caractère de série associé au préfixe G. Désigne le district et se trouve à la fin de la série. |
| Z | suffix | letters | Kabupaten Tegal | Jawa Tengah | oui | Caractère de série associé au préfixe G. Désigne le district et se trouve à la fin de la série. |
| A | suffix | letters | Kota Semarang | Jawa Tengah | oui | Caractère de série associé au préfixe H. Désigne le district et se trouve à la fin de la série. |
| AAG | suffix | letters | Kota Semarang | Jawa Tengah | oui | Caractère de série associé au préfixe H. Désigne le district et se trouve à la fin de la série. Attesté dans le tableau uniquement pour les voitures particulières. Série spéciale de la ville de Semarang ; interprétée comme allant de AAG à FAG, avec AG fixe. |
| B | suffix | letters | Kota Salatiga | Jawa Tengah | oui | Caractère de série associé au préfixe H. Désigne le district et se trouve à la fin de la série. |
| BAG | suffix | letters | Kota Semarang | Jawa Tengah | oui | Caractère de série associé au préfixe H. Désigne le district et se trouve à la fin de la série. Attesté dans le tableau uniquement pour les voitures particulières. Série spéciale de la ville de Semarang ; interprétée comme allant de AAG à FAG, avec AG fixe. |
| C | suffix | letters | Kabupaten Semarang | Jawa Tengah | oui | Caractère de série associé au préfixe H. Désigne le district et se trouve à la fin de la série. |
| CAG | suffix | letters | Kota Semarang | Jawa Tengah | oui | Caractère de série associé au préfixe H. Désigne le district et se trouve à la fin de la série. Attesté dans le tableau uniquement pour les voitures particulières. Série spéciale de la ville de Semarang ; interprétée comme allant de AAG à FAG, avec AG fixe. |
| D | suffix | letters | Kendal | Jawa Tengah | oui | Caractère de série associé au préfixe H. Désigne le district et se trouve à la fin de la série. |
| DAG | suffix | letters | Kota Semarang | Jawa Tengah | oui | Caractère de série associé au préfixe H. Désigne le district et se trouve à la fin de la série. Attesté dans le tableau uniquement pour les voitures particulières. Série spéciale de la ville de Semarang ; interprétée comme allant de AAG à FAG, avec AG fixe. |
| E | suffix | letters | Demak | Jawa Tengah | oui | Caractère de série associé au préfixe H. Désigne le district et se trouve à la fin de la série. |
| EAG | suffix | letters | Kota Semarang | Jawa Tengah | oui | Caractère de série associé au préfixe H. Désigne le district et se trouve à la fin de la série. Attesté dans le tableau uniquement pour les voitures particulières. Série spéciale de la ville de Semarang ; interprétée comme allant de AAG à FAG, avec AG fixe. |
| F | suffix | letters | Kota Semarang | Jawa Tengah | oui | Caractère de série associé au préfixe H. Désigne le district et se trouve à la fin de la série. Attesté dans le tableau uniquement pour les motos. |
| FAG | suffix | letters | Kota Semarang | Jawa Tengah | oui | Caractère de série associé au préfixe H. Désigne le district et se trouve à la fin de la série. Attesté dans le tableau uniquement pour les voitures particulières. Série spéciale de la ville de Semarang ; interprétée comme allant de AAG à FAG, avec AG fixe. |
| G | suffix | letters | Kota Semarang | Jawa Tengah | oui | Caractère de série associé au préfixe H. Désigne le district et se trouve à la fin de la série. Attesté dans le tableau uniquement pour les motos. |
| H | suffix | letters | Kota Semarang | Jawa Tengah | oui | Caractère de série associé au préfixe H. Désigne le district et se trouve à la fin de la série. Attesté dans le tableau uniquement pour les motos. |
| I | suffix | letters | Kabupaten Semarang | Jawa Tengah | oui | Caractère de série associé au préfixe H. Désigne le district et se trouve à la fin de la série. |
| J | suffix | letters | Demak | Jawa Tengah | oui | Caractère de série associé au préfixe H. Désigne le district et se trouve à la fin de la série. |
| K | suffix | letters | Kota Salatiga | Jawa Tengah | oui | Caractère de série associé au préfixe H. Désigne le district et se trouve à la fin de la série. |
| L | suffix | letters | Kabupaten Semarang | Jawa Tengah | oui | Caractère de série associé au préfixe H. Désigne le district et se trouve à la fin de la série. |
| M | suffix | letters | Kendal | Jawa Tengah | oui | Caractère de série associé au préfixe H. Désigne le district et se trouve à la fin de la série. |
| N | suffix | letters | Demak | Jawa Tengah | oui | Caractère de série associé au préfixe H. Désigne le district et se trouve à la fin de la série. |
| O | suffix | letters | Kota Semarang | Jawa Tengah | oui | Caractère de série associé au préfixe H. Désigne le district et se trouve à la fin de la série. |
| P | suffix | letters | Kota Semarang | Jawa Tengah | oui | Caractère de série associé au préfixe H. Désigne le district et se trouve à la fin de la série. Attesté dans le tableau uniquement pour les motos. |
| Q | suffix | letters | Kota Semarang | Jawa Tengah | oui | Caractère de série associé au préfixe H. Désigne le district et se trouve à la fin de la série. Attesté dans le tableau uniquement pour les motos. |
| R | suffix | letters | Kota Semarang | Jawa Tengah | oui | Caractère de série associé au préfixe H. Désigne le district et se trouve à la fin de la série. Attesté dans le tableau uniquement pour les motos. |
| S | suffix | letters | Kota Semarang | Jawa Tengah | oui | Caractère de série associé au préfixe H. Désigne le district et se trouve à la fin de la série. Attesté dans le tableau uniquement pour les motos. |
| T | suffix | letters | Kota Salatiga | Jawa Tengah | oui | Caractère de série associé au préfixe H. Désigne le district et se trouve à la fin de la série. |
| U | suffix | letters | Kendal | Jawa Tengah | oui | Caractère de série associé au préfixe H. Désigne le district et se trouve à la fin de la série. |
| V | suffix | letters | Kabupaten Semarang | Jawa Tengah | oui | Caractère de série associé au préfixe H. Désigne le district et se trouve à la fin de la série. |
| W | suffix | letters | Kota Semarang | Jawa Tengah | oui | Caractère de série associé au préfixe H. Désigne le district et se trouve à la fin de la série. Attesté dans le tableau uniquement pour les motos. |
| X | suffix | letters | Kota Semarang | Jawa Tengah | oui | Caractère de série associé au préfixe H. Désigne le district et se trouve à la fin de la série. Attesté dans le tableau uniquement pour les voitures particulières. |
| Y | suffix | letters | Kota Semarang | Jawa Tengah | oui | Caractère de série associé au préfixe H. Désigne le district et se trouve à la fin de la série. Attesté dans le tableau uniquement pour les motos. |
| Z | suffix | letters | Kota Semarang | Jawa Tengah | oui | Caractère de série associé au préfixe H. Désigne le district et se trouve à la fin de la série. Attesté dans le tableau uniquement pour les motos. |
| A | suffix | letters | Pati | Jawa Tengah | oui | Caractère de série associé au préfixe K. Désigne le district et se trouve à la fin de la série. |
| B | suffix | letters | Kudus | Jawa Tengah | oui | Caractère de série associé au préfixe K. Désigne le district et se trouve à la fin de la série. |
| C | suffix | letters | Jepara | Jawa Tengah | oui | Caractère de série associé au préfixe K. Désigne le district et se trouve à la fin de la série. |
| D | suffix | letters | Rembang | Jawa Tengah | oui | Caractère de série associé au préfixe K. Désigne le district et se trouve à la fin de la série. |
| E | suffix | letters | Blora | Jawa Tengah | oui | Caractère de série associé au préfixe K. Désigne le district et se trouve à la fin de la série. |
| F | suffix | letters | Grobogan | Jawa Tengah | oui | Caractère de série associé au préfixe K. Désigne le district et se trouve à la fin de la série. |
| G | suffix | letters | Pati | Jawa Tengah | oui | Caractère de série associé au préfixe K. Désigne le district et se trouve à la fin de la série. |
| H | suffix | letters | Pati | Jawa Tengah | oui | Caractère de série associé au préfixe K. Désigne le district et se trouve à la fin de la série. |
| I | suffix | letters | Rembang | Jawa Tengah | oui | Caractère de série associé au préfixe K. Désigne le district et se trouve à la fin de la série. Attesté dans le tableau uniquement pour les voitures particulières. |
| J | suffix | letters | Grobogan | Jawa Tengah | oui | Caractère de série associé au préfixe K. Désigne le district et se trouve à la fin de la série. |
| K | suffix | letters | Kudus | Jawa Tengah | oui | Caractère de série associé au préfixe K. Désigne le district et se trouve à la fin de la série. |
| L | suffix | letters | Jepara | Jawa Tengah | oui | Caractère de série associé au préfixe K. Désigne le district et se trouve à la fin de la série. |
| M | suffix | letters | Rembang | Jawa Tengah | oui | Caractère de série associé au préfixe K. Désigne le district et se trouve à la fin de la série. |
| N | suffix | letters | Blora | Jawa Tengah | oui | Caractère de série associé au préfixe K. Désigne le district et se trouve à la fin de la série. |
| O | suffix | letters | Kudus | Jawa Tengah | oui | Caractère de série associé au préfixe K. Désigne le district et se trouve à la fin de la série. |
| P | suffix | letters | Grobogan | Jawa Tengah | oui | Caractère de série associé au préfixe K. Désigne le district et se trouve à la fin de la série. |
| Q | suffix | letters | Jepara | Jawa Tengah | oui | Caractère de série associé au préfixe K. Désigne le district et se trouve à la fin de la série. |
| R | suffix | letters | Kudus | Jawa Tengah | oui | Caractère de série associé au préfixe K. Désigne le district et se trouve à la fin de la série. |
| S | suffix | letters | Pati | Jawa Tengah | oui | Caractère de série associé au préfixe K. Désigne le district et se trouve à la fin de la série. |
| T | suffix | letters | Kudus | Jawa Tengah | oui | Caractère de série associé au préfixe K. Désigne le district et se trouve à la fin de la série. Attesté dans le tableau uniquement pour les motos. |
| U | suffix | letters | Pati | Jawa Tengah | oui | Caractère de série associé au préfixe K. Désigne le district et se trouve à la fin de la série. Attesté dans le tableau uniquement pour les motos. |
| V | suffix | letters | Jepara | Jawa Tengah | oui | Caractère de série associé au préfixe K. Désigne le district et se trouve à la fin de la série. |
| W | suffix | letters | Rembang | Jawa Tengah | oui | Caractère de série associé au préfixe K. Désigne le district et se trouve à la fin de la série. |
| Y | suffix | letters | Blora | Jawa Tengah | oui | Caractère de série associé au préfixe K. Désigne le district et se trouve à la fin de la série. |
| Z | suffix | letters | Grobogan | Jawa Tengah | oui | Caractère de série associé au préfixe K. Désigne le district et se trouve à la fin de la série. |
| A | embedded | letters | Kota Pontianak | Kalimantan Barat | oui | Caractère de série associé au préfixe KB. Désigne le district et se trouve au début de la série qui suit le numéro. |
| B | embedded | letters | Mempawah | Kalimantan Barat | oui | Caractère de série associé au préfixe KB. Désigne le district et se trouve au début de la série qui suit le numéro. |
| C | embedded | letters | Kota Singkawang | Kalimantan Barat | oui | Caractère de série associé au préfixe KB. Désigne le district et se trouve au début de la série qui suit le numéro. |
| D | embedded | letters | Sanggau | Kalimantan Barat | oui | Caractère de série associé au préfixe KB. Désigne le district et se trouve au début de la série qui suit le numéro. |
| E | embedded | letters | Sintang | Kalimantan Barat | oui | Caractère de série associé au préfixe KB. Désigne le district et se trouve au début de la série qui suit le numéro. |
| F | embedded | letters | Kapuas Hulu | Kalimantan Barat | oui | Caractère de série associé au préfixe KB. Désigne le district et se trouve au début de la série qui suit le numéro. |
| G | embedded | letters | Ketapang | Kalimantan Barat | oui | Caractère de série associé au préfixe KB. Désigne le district et se trouve au début de la série qui suit le numéro. |
| H | embedded | letters | Kota Pontianak | Kalimantan Barat | oui | Caractère de série associé au préfixe KB. Désigne le district et se trouve au début de la série qui suit le numéro. |
| J | embedded | letters | Melawi | Kalimantan Barat | oui | Caractère de série associé au préfixe KB. Désigne le district et se trouve au début de la série qui suit le numéro. |
| K | embedded | letters | Bengkayang | Kalimantan Barat | oui | Caractère de série associé au préfixe KB. Désigne le district et se trouve au début de la série qui suit le numéro. |
| L | embedded | letters | Landak | Kalimantan Barat | oui | Caractère de série associé au préfixe KB. Désigne le district et se trouve au début de la série qui suit le numéro. |
| M | embedded | letters | Kubu Raya | Kalimantan Barat | oui | Caractère de série associé au préfixe KB. Désigne le district et se trouve au début de la série qui suit le numéro. |
| N | embedded | letters | Kubu Raya | Kalimantan Barat | oui | Caractère de série associé au préfixe KB. Désigne le district et se trouve au début de la série qui suit le numéro. |
| O | embedded | letters | Kota Pontianak | Kalimantan Barat | oui | Caractère de série associé au préfixe KB. Désigne le district et se trouve au début de la série qui suit le numéro. |
| P | embedded | letters | Sambas | Kalimantan Barat | oui | Caractère de série associé au préfixe KB. Désigne le district et se trouve au début de la série qui suit le numéro. |
| Q | embedded | letters | Kota Pontianak | Kalimantan Barat | oui | Caractère de série associé au préfixe KB. Désigne le district et se trouve au début de la série qui suit le numéro. |
| S | embedded | letters | Kota Pontianak | Kalimantan Barat | oui | Caractère de série associé au préfixe KB. Désigne le district et se trouve au début de la série qui suit le numéro. Attesté dans le tableau uniquement pour les motos. |
| T | embedded | letters | Sambas | Kalimantan Barat | oui | Caractère de série associé au préfixe KB. Désigne le district et se trouve au début de la série qui suit le numéro. |
| U | embedded | letters | Sanggau | Kalimantan Barat | oui | Caractère de série associé au préfixe KB. Désigne le district et se trouve au début de la série qui suit le numéro. |
| V | embedded | letters | Sekadau | Kalimantan Barat | oui | Caractère de série associé au préfixe KB. Désigne le district et se trouve au début de la série qui suit le numéro. |
| W | embedded | letters | Kota Pontianak | Kalimantan Barat | oui | Caractère de série associé au préfixe KB. Désigne le district et se trouve au début de la série qui suit le numéro. Attesté dans le tableau uniquement pour les motos. |
| Y | embedded | letters | Kota Singkawang | Kalimantan Barat | oui | Caractère de série associé au préfixe KB. Désigne le district et se trouve au début de la série qui suit le numéro. |
| Z | embedded | letters | Kayong Utara | Kalimantan Barat | oui | Caractère de série associé au préfixe KB. Désigne le district et se trouve au début de la série qui suit le numéro. |
| A | embedded | letters | Kota Palangkaraya | Kalimantan Tengah | oui | Caractère de série associé au préfixe KH. Désigne le district et se trouve au début de la série qui suit le numéro. |
| B | embedded | letters | Kapuas | Kalimantan Tengah | oui | Caractère de série associé au préfixe KH. Désigne le district et se trouve au début de la série qui suit le numéro. |
| C | embedded | letters | Kapuas | Kalimantan Tengah | oui | Caractère de série associé au préfixe KH. Désigne le district et se trouve au début de la série qui suit le numéro. |
| D | embedded | letters | Barito Selatan | Kalimantan Tengah | oui | Caractère de série associé au préfixe KH. Désigne le district et se trouve au début de la série qui suit le numéro. |
| E | embedded | letters | Barito Utara | Kalimantan Tengah | oui | Caractère de série associé au préfixe KH. Désigne le district et se trouve au début de la série qui suit le numéro. |
| F | embedded | letters | Kotawaringin Timur | Kalimantan Tengah | oui | Caractère de série associé au préfixe KH. Désigne le district et se trouve au début de la série qui suit le numéro. |
| G | embedded | letters | Kotawaringin Barat | Kalimantan Tengah | oui | Caractère de série associé au préfixe KH. Désigne le district et se trouve au début de la série qui suit le numéro. |
| H | embedded | letters | Gunung Mas | Kalimantan Tengah | oui | Caractère de série associé au préfixe KH. Désigne le district et se trouve au début de la série qui suit le numéro. |
| J | embedded | letters | Pulang Pisau | Kalimantan Tengah | oui | Caractère de série associé au préfixe KH. Désigne le district et se trouve au début de la série qui suit le numéro. |
| K | embedded | letters | Barito Timur | Kalimantan Tengah | oui | Caractère de série associé au préfixe KH. Désigne le district et se trouve au début de la série qui suit le numéro. |
| L | embedded | letters | Kotawaringin Timur | Kalimantan Tengah | oui | Caractère de série associé au préfixe KH. Désigne le district et se trouve au début de la série qui suit le numéro. |
| M | embedded | letters | Murung Raya | Kalimantan Tengah | oui | Caractère de série associé au préfixe KH. Désigne le district et se trouve au début de la série qui suit le numéro. |
| N | embedded | letters | Katingan | Kalimantan Tengah | oui | Caractère de série associé au préfixe KH. Désigne le district et se trouve au début de la série qui suit le numéro. |
| P | embedded | letters | Seruyan | Kalimantan Tengah | oui | Caractère de série associé au préfixe KH. Désigne le district et se trouve au début de la série qui suit le numéro. |
| Q | embedded | letters | Kota Palangkaraya | Kalimantan Tengah | oui | Caractère de série associé au préfixe KH. Désigne le district et se trouve au début de la série qui suit le numéro. |
| R | embedded | letters | Lamandau | Kalimantan Tengah | oui | Caractère de série associé au préfixe KH. Désigne le district et se trouve au début de la série qui suit le numéro. |
| S | embedded | letters | Sukamara | Kalimantan Tengah | oui | Caractère de série associé au préfixe KH. Désigne le district et se trouve au début de la série qui suit le numéro. |
| T | embedded | letters | Kota Palangkaraya | Kalimantan Tengah | oui | Caractère de série associé au préfixe KH. Désigne le district et se trouve au début de la série qui suit le numéro. |
| U | embedded | letters | Kapuas | Kalimantan Tengah | oui | Caractère de série associé au préfixe KH. Désigne le district et se trouve au début de la série qui suit le numéro. |
| V | embedded | letters | Kotawaringin Barat | Kalimantan Tengah | oui | Caractère de série associé au préfixe KH. Désigne le district et se trouve au début de la série qui suit le numéro. |
| W | embedded | letters | Kotawaringin Timur | Kalimantan Tengah | oui | Caractère de série associé au préfixe KH. Désigne le district et se trouve au début de la série qui suit le numéro. |
| Y | embedded | letters | Kota Palangkaraya | Kalimantan Tengah | oui | Caractère de série associé au préfixe KH. Désigne le district et se trouve au début de la série qui suit le numéro. |
| A | embedded | letters | Kota Balikpapan | Kalimantan Timur | oui | Caractère de série associé au préfixe KT. Désigne le district et se trouve au début de la série qui suit le numéro. |
| B | embedded | letters | Kota Samarinda | Kalimantan Timur | oui | Caractère de série associé au préfixe KT. Désigne le district et se trouve au début de la série qui suit le numéro. |
| C | embedded | letters | Kutai Kartanegara | Kalimantan Timur | oui | Caractère de série associé au préfixe KT. Désigne le district et se trouve au début de la série qui suit le numéro. |
| D | embedded | letters | Kota Bontang | Kalimantan Timur | oui | Caractère de série associé au préfixe KT. Désigne le district et se trouve au début de la série qui suit le numéro. |
| E | embedded | letters | Paser | Kalimantan Timur | oui | Caractère de série associé au préfixe KT. Désigne le district et se trouve au début de la série qui suit le numéro. |
| F | embedded | letters | Kota Samarinda | Kalimantan Timur | oui | Caractère de série associé au préfixe KT. Désigne le district et se trouve au début de la série qui suit le numéro. |
| G | embedded | letters | Berau | Kalimantan Timur | oui | Caractère de série associé au préfixe KT. Désigne le district et se trouve au début de la série qui suit le numéro. |
| H | embedded | letters | Kota Balikpapan | Kalimantan Timur | oui | Caractère de série associé au préfixe KT. Désigne le district et se trouve au début de la série qui suit le numéro. |
| I | embedded | letters | Kota Samarinda | Kalimantan Timur | oui | Caractère de série associé au préfixe KT. Désigne le district et se trouve au début de la série qui suit le numéro. |
| K | embedded | letters | Kota Balikpapan | Kalimantan Timur | oui | Caractère de série associé au préfixe KT. Désigne le district et se trouve au début de la série qui suit le numéro. |
| L | embedded | letters | Kota Balikpapan | Kalimantan Timur | oui | Caractère de série associé au préfixe KT. Désigne le district et se trouve au début de la série qui suit le numéro. |
| M | embedded | letters | Kota Samarinda | Kalimantan Timur | oui | Caractère de série associé au préfixe KT. Désigne le district et se trouve au début de la série qui suit le numéro. |
| N | embedded | letters | Kota Samarinda | Kalimantan Timur | oui | Caractère de série associé au préfixe KT. Désigne le district et se trouve au début de la série qui suit le numéro. Attesté dans le tableau uniquement pour les motos. |
| O | embedded | letters | Kutai Kartanegara | Kalimantan Timur | oui | Caractère de série associé au préfixe KT. Désigne le district et se trouve au début de la série qui suit le numéro. |
| P | embedded | letters | Kutai Barat | Kalimantan Timur | oui | Caractère de série associé au préfixe KT. Désigne le district et se trouve au début de la série qui suit le numéro. |
| Q | embedded | letters | Kota Bontang | Kalimantan Timur | oui | Caractère de série associé au préfixe KT. Désigne le district et se trouve au début de la série qui suit le numéro. |
| R | embedded | letters | Kutai Timur | Kalimantan Timur | oui | Caractère de série associé au préfixe KT. Désigne le district et se trouve au début de la série qui suit le numéro. |
| T | embedded | letters | Mahakam Ulu | Kalimantan Timur | oui | Caractère de série associé au préfixe KT. Désigne le district et se trouve au début de la série qui suit le numéro. |
| U | embedded | letters | Kutai Kartanegara | Kalimantan Timur | oui | Caractère de série associé au préfixe KT. Désigne le district et se trouve au début de la série qui suit le numéro. Attesté dans le tableau uniquement pour les motos. |
| V | embedded | letters | Penajam Paser Utara | Kalimantan Timur | oui | Caractère de série associé au préfixe KT. Désigne le district et se trouve au début de la série qui suit le numéro. |
| W | embedded | letters | Kota Samarinda | Kalimantan Timur | oui | Caractère de série associé au préfixe KT. Désigne le district et se trouve au début de la série qui suit le numéro. Attesté dans le tableau uniquement pour les motos. |
| Y | embedded | letters | Kota Balikpapan | Kalimantan Timur | oui | Caractère de série associé au préfixe KT. Désigne le district et se trouve au début de la série qui suit le numéro. Attesté dans le tableau uniquement pour les motos. |
| Z | embedded | letters | Kota Balikpapan | Kalimantan Timur | oui | Caractère de série associé au préfixe KT. Désigne le district et se trouve au début de la série qui suit le numéro. Attesté dans le tableau uniquement pour les motos. |
| A | embedded | letters | Bulungan | Kalimantan Utara | oui | Caractère de série associé au préfixe KU. Désigne le district et se trouve au début de la série qui suit le numéro. |
| B | embedded | letters | Bulungan | Kalimantan Utara | oui | Caractère de série associé au préfixe KU. Désigne le district et se trouve au début de la série qui suit le numéro. |
| G | embedded | letters | Kota Tarakan | Kalimantan Utara | oui | Caractère de série associé au préfixe KU. Désigne le district et se trouve au début de la série qui suit le numéro. |
| H | embedded | letters | Tana Tidung | Kalimantan Utara | oui | Caractère de série associé au préfixe KU. Désigne le district et se trouve au début de la série qui suit le numéro. |
| J | embedded | letters | Kota Tarakan | Kalimantan Utara | oui | Caractère de série associé au préfixe KU. Désigne le district et se trouve au début de la série qui suit le numéro. Attesté dans le tableau uniquement pour les motos. |
| N | embedded | letters | Nunukan | Kalimantan Utara | oui | Caractère de série associé au préfixe KU. Désigne le district et se trouve au début de la série qui suit le numéro. |
| P | embedded | letters | Nunukan | Kalimantan Utara | oui | Caractère de série associé au préfixe KU. Désigne le district et se trouve au début de la série qui suit le numéro. Attesté dans le tableau uniquement pour les motos. |
| S | embedded | letters | Malinau | Kalimantan Utara | oui | Caractère de série associé au préfixe KU. Désigne le district et se trouve au début de la série qui suit le numéro. |
| A | embedded | letters | Kota Surabaya | Jawa Timur | oui | Caractère de série associé au préfixe L. Désigne le district et se trouve au début de la série qui suit le numéro. |
| B | embedded | letters | Kota Surabaya | Jawa Timur | oui | Caractère de série associé au préfixe L. Désigne le district et se trouve au début de la série qui suit le numéro. |
| C | embedded | letters | Kota Surabaya | Jawa Timur | oui | Caractère de série associé au préfixe L. Désigne le district et se trouve au début de la série qui suit le numéro. |
| D | embedded | letters | Kota Surabaya | Jawa Timur | oui | Caractère de série associé au préfixe L. Désigne le district et se trouve au début de la série qui suit le numéro. |
| E | embedded | letters | Kota Surabaya | Jawa Timur | oui | Caractère de série associé au préfixe L. Désigne le district et se trouve au début de la série qui suit le numéro. Attesté dans le tableau uniquement pour les motos. |
| F | embedded | letters | Kota Surabaya | Jawa Timur | oui | Caractère de série associé au préfixe L. Désigne le district et se trouve au début de la série qui suit le numéro. Attesté dans le tableau uniquement pour les motos. |
| G | embedded | letters | Kota Surabaya | Jawa Timur | oui | Caractère de série associé au préfixe L. Désigne le district et se trouve au début de la série qui suit le numéro. Attesté dans le tableau uniquement pour les motos. |
| H | embedded | letters | Kota Surabaya | Jawa Timur | oui | Caractère de série associé au préfixe L. Désigne le district et se trouve au début de la série qui suit le numéro. Attesté dans le tableau uniquement pour les motos. |
| I | embedded | letters | Kota Surabaya | Jawa Timur | oui | Caractère de série associé au préfixe L. Désigne le district et se trouve au début de la série qui suit le numéro. Attesté dans le tableau uniquement pour les motos. |
| J | embedded | letters | Kota Surabaya | Jawa Timur | oui | Caractère de série associé au préfixe L. Désigne le district et se trouve au début de la série qui suit le numéro. Attesté dans le tableau uniquement pour les motos. |
| K | embedded | letters | Kota Surabaya | Jawa Timur | oui | Caractère de série associé au préfixe L. Désigne le district et se trouve au début de la série qui suit le numéro. Attesté dans le tableau uniquement pour les motos. |
| L | embedded | letters | Kota Surabaya | Jawa Timur | oui | Caractère de série associé au préfixe L. Désigne le district et se trouve au début de la série qui suit le numéro. Attesté dans le tableau uniquement pour les motos. |
| M | embedded | letters | Kota Surabaya | Jawa Timur | oui | Caractère de série associé au préfixe L. Désigne le district et se trouve au début de la série qui suit le numéro. Attesté dans le tableau uniquement pour les motos. |
| N | embedded | letters | Kota Surabaya | Jawa Timur | oui | Caractère de série associé au préfixe L. Désigne le district et se trouve au début de la série qui suit le numéro. Attesté dans le tableau uniquement pour les motos. |
| O | embedded | letters | Kota Surabaya | Jawa Timur | oui | Caractère de série associé au préfixe L. Désigne le district et se trouve au début de la série qui suit le numéro. Attesté dans le tableau uniquement pour les motos. |
| P | embedded | letters | Kota Surabaya | Jawa Timur | oui | Caractère de série associé au préfixe L. Désigne le district et se trouve au début de la série qui suit le numéro. Attesté dans le tableau uniquement pour les motos. |
| Q | embedded | letters | Kota Surabaya | Jawa Timur | oui | Caractère de série associé au préfixe L. Désigne le district et se trouve au début de la série qui suit le numéro. Attesté dans le tableau uniquement pour les motos. |
| R | embedded | letters | Kota Surabaya | Jawa Timur | oui | Caractère de série associé au préfixe L. Désigne le district et se trouve au début de la série qui suit le numéro. Attesté dans le tableau uniquement pour les motos. |
| S | embedded | letters | Kota Surabaya | Jawa Timur | oui | Caractère de série associé au préfixe L. Désigne le district et se trouve au début de la série qui suit le numéro. Attesté dans le tableau uniquement pour les motos. |
| T | embedded | letters | Kota Surabaya | Jawa Timur | oui | Caractère de série associé au préfixe L. Désigne le district et se trouve au début de la série qui suit le numéro. Attesté dans le tableau uniquement pour les motos. |
| U | embedded | letters | Kota Surabaya | Jawa Timur | oui | Caractère de série associé au préfixe L. Désigne le district et se trouve au début de la série qui suit le numéro. Attesté dans le tableau uniquement pour les motos. |
| V | embedded | letters | Kota Surabaya | Jawa Timur | oui | Caractère de série associé au préfixe L. Désigne le district et se trouve au début de la série qui suit le numéro. Attesté dans le tableau uniquement pour les motos. |
| W | embedded | letters | Kota Surabaya | Jawa Timur | oui | Caractère de série associé au préfixe L. Désigne le district et se trouve au début de la série qui suit le numéro. Attesté dans le tableau uniquement pour les motos. |
| X | embedded | letters | Kota Surabaya | Jawa Timur | oui | Caractère de série associé au préfixe L. Désigne le district et se trouve au début de la série qui suit le numéro. Attesté dans le tableau uniquement pour les motos. |
| Y | embedded | letters | Kota Surabaya | Jawa Timur | oui | Caractère de série associé au préfixe L. Désigne le district et se trouve au début de la série qui suit le numéro. Attesté dans le tableau uniquement pour les motos. |
| Z | embedded | letters | Kota Surabaya | Jawa Timur | oui | Caractère de série associé au préfixe L. Désigne le district et se trouve au début de la série qui suit le numéro. Attesté dans le tableau uniquement pour les motos. |
| A | embedded | letters | Pamekasan | Jawa Timur | oui | Caractère de série associé au préfixe M. Désigne le district et se trouve au début de la série qui suit le numéro. |
| B | embedded | letters | Pamekasan | Jawa Timur | oui | Caractère de série associé au préfixe M. Désigne le district et se trouve au début de la série qui suit le numéro. |
| C | embedded | letters | Pamekasan | Jawa Timur | oui | Caractère de série associé au préfixe M. Désigne le district et se trouve au début de la série qui suit le numéro. |
| D | embedded | letters | Pamekasan | Jawa Timur | oui | Caractère de série associé au préfixe M. Désigne le district et se trouve au début de la série qui suit le numéro. |
| E | embedded | letters | Pamekasan | Jawa Timur | oui | Caractère de série associé au préfixe M. Désigne le district et se trouve au début de la série qui suit le numéro. Attesté dans le tableau uniquement pour les motos. |
| F | embedded | letters | Pamekasan | Jawa Timur | oui | Caractère de série associé au préfixe M. Désigne le district et se trouve au début de la série qui suit le numéro. Attesté dans le tableau uniquement pour les motos. |
| G | embedded | letters | Bangkalan | Jawa Timur | oui | Caractère de série associé au préfixe M. Désigne le district et se trouve au début de la série qui suit le numéro. |
| H | embedded | letters | Bangkalan | Jawa Timur | oui | Caractère de série associé au préfixe M. Désigne le district et se trouve au début de la série qui suit le numéro. |
| I | embedded | letters | Bangkalan | Jawa Timur | oui | Caractère de série associé au préfixe M. Désigne le district et se trouve au début de la série qui suit le numéro. |
| J | embedded | letters | Bangkalan | Jawa Timur | oui | Caractère de série associé au préfixe M. Désigne le district et se trouve au début de la série qui suit le numéro. |
| K | embedded | letters | Bangkalan | Jawa Timur | oui | Caractère de série associé au préfixe M. Désigne le district et se trouve au début de la série qui suit le numéro. Attesté dans le tableau uniquement pour les motos. |
| L | embedded | letters | Bangkalan | Jawa Timur | oui | Caractère de série associé au préfixe M. Désigne le district et se trouve au début de la série qui suit le numéro. Attesté dans le tableau uniquement pour les motos. |
| M | embedded | letters | Bangkalan | Jawa Timur | oui | Caractère de série associé au préfixe M. Désigne le district et se trouve au début de la série qui suit le numéro. Attesté dans le tableau uniquement pour les motos. |
| N | embedded | letters | Sampang | Jawa Timur | oui | Caractère de série associé au préfixe M. Désigne le district et se trouve au début de la série qui suit le numéro. |
| O | embedded | letters | Sampang | Jawa Timur | oui | Caractère de série associé au préfixe M. Désigne le district et se trouve au début de la série qui suit le numéro. |
| P | embedded | letters | Sampang | Jawa Timur | oui | Caractère de série associé au préfixe M. Désigne le district et se trouve au début de la série qui suit le numéro. |
| Q | embedded | letters | Sampang | Jawa Timur | oui | Caractère de série associé au préfixe M. Désigne le district et se trouve au début de la série qui suit le numéro. |
| R | embedded | letters | Sampang | Jawa Timur | oui | Caractère de série associé au préfixe M. Désigne le district et se trouve au début de la série qui suit le numéro. Attesté dans le tableau uniquement pour les motos. |
| S | embedded | letters | Sampang | Jawa Timur | oui | Caractère de série associé au préfixe M. Désigne le district et se trouve au début de la série qui suit le numéro. Attesté dans le tableau uniquement pour les motos. |
| T | embedded | letters | Sumenep | Jawa Timur | oui | Caractère de série associé au préfixe M. Désigne le district et se trouve au début de la série qui suit le numéro. |
| U | embedded | letters | Sumenep | Jawa Timur | oui | Caractère de série associé au préfixe M. Désigne le district et se trouve au début de la série qui suit le numéro. |
| V | embedded | letters | Sumenep | Jawa Timur | oui | Caractère de série associé au préfixe M. Désigne le district et se trouve au début de la série qui suit le numéro. |
| W | embedded | letters | Sumenep | Jawa Timur | oui | Caractère de série associé au préfixe M. Désigne le district et se trouve au début de la série qui suit le numéro. |
| X | embedded | letters | Sumenep | Jawa Timur | oui | Caractère de série associé au préfixe M. Désigne le district et se trouve au début de la série qui suit le numéro. Attesté dans le tableau uniquement pour les motos. |
| Y | embedded | letters | Sumenep | Jawa Timur | oui | Caractère de série associé au préfixe M. Désigne le district et se trouve au début de la série qui suit le numéro. Attesté dans le tableau uniquement pour les motos. |
| Z | embedded | letters | Sumenep | Jawa Timur | oui | Caractère de série associé au préfixe M. Désigne le district et se trouve au début de la série qui suit le numéro. Attesté dans le tableau uniquement pour les motos. |
| A | embedded | letters | Kota Malang | Jawa Timur | oui | Caractère de série associé au préfixe N. Désigne le district et se trouve au début de la série qui suit le numéro. |
| B | embedded | letters | Kota Malang | Jawa Timur | oui | Caractère de série associé au préfixe N. Désigne le district et se trouve au début de la série qui suit le numéro. Attesté dans le tableau uniquement pour les motos. |
| C | embedded | letters | Kota Malang | Jawa Timur | oui | Caractère de série associé au préfixe N. Désigne le district et se trouve au début de la série qui suit le numéro. Attesté dans le tableau uniquement pour les motos. |
| D | embedded | letters | Kota Malang | Jawa Timur | oui | Caractère de série associé au préfixe N. Désigne le district et se trouve au début de la série qui suit le numéro. Attesté dans le tableau uniquement pour les motos. |
| E | embedded | letters | Kabupaten Malang | Jawa Timur | oui | Caractère de série associé au préfixe N. Désigne le district et se trouve au début de la série qui suit le numéro. |
| F | embedded | letters | Kabupaten Malang | Jawa Timur | oui | Caractère de série associé au préfixe N. Désigne le district et se trouve au début de la série qui suit le numéro. |
| G | embedded | letters | Kabupaten Malang | Jawa Timur | oui | Caractère de série associé au préfixe N. Désigne le district et se trouve au début de la série qui suit le numéro. |
| H | embedded | letters | Kabupaten Malang | Jawa Timur | oui | Caractère de série associé au préfixe N. Désigne le district et se trouve au début de la série qui suit le numéro. |
| I | embedded | letters | Kabupaten Malang | Jawa Timur | oui | Caractère de série associé au préfixe N. Désigne le district et se trouve au début de la série qui suit le numéro. Attesté dans le tableau uniquement pour les motos. |
| J | embedded | letters | Kota Batu | Jawa Timur | oui | Caractère de série associé au préfixe N. Désigne le district et se trouve au début de la série qui suit le numéro. |
| K | embedded | letters | Kota Batu | Jawa Timur | oui | Caractère de série associé au préfixe N. Désigne le district et se trouve au début de la série qui suit le numéro. |
| L | embedded | letters | Kota Batu | Jawa Timur | oui | Caractère de série associé au préfixe N. Désigne le district et se trouve au début de la série qui suit le numéro. |
| M | embedded | letters | Kabupaten Probolinggo | Jawa Timur | oui | Caractère de série associé au préfixe N. Désigne le district et se trouve au début de la série qui suit le numéro. |
| N | embedded | letters | Kabupaten Probolinggo | Jawa Timur | oui | Caractère de série associé au préfixe N. Désigne le district et se trouve au début de la série qui suit le numéro. |
| O | embedded | letters | Kabupaten Probolinggo | Jawa Timur | oui | Caractère de série associé au préfixe N. Désigne le district et se trouve au début de la série qui suit le numéro. |
| P | embedded | letters | Kota Probolinggo | Jawa Timur | oui | Caractère de série associé au préfixe N. Désigne le district et se trouve au début de la série qui suit le numéro. |
| Q | embedded | letters | Kota Probolinggo | Jawa Timur | oui | Caractère de série associé au préfixe N. Désigne le district et se trouve au début de la série qui suit le numéro. |
| R | embedded | letters | Kota Probolinggo | Jawa Timur | oui | Caractère de série associé au préfixe N. Désigne le district et se trouve au début de la série qui suit le numéro. |
| T | embedded | letters | Kabupaten Pasuruan | Jawa Timur | oui | Caractère de série associé au préfixe N. Désigne le district et se trouve au début de la série qui suit le numéro. |
| U | embedded | letters | Lumajang | Jawa Timur | oui | Caractère de série associé au préfixe N. Désigne le district et se trouve au début de la série qui suit le numéro. |
| V | embedded | letters | Kota Pasuruan | Jawa Timur | oui | Caractère de série associé au préfixe N. Désigne le district et se trouve au début de la série qui suit le numéro. |
| W | embedded | letters | Kota Pasuruan | Jawa Timur | oui | Caractère de série associé au préfixe N. Désigne le district et se trouve au début de la série qui suit le numéro. |
| X | embedded | letters | Kota Pasuruan | Jawa Timur | oui | Caractère de série associé au préfixe N. Désigne le district et se trouve au début de la série qui suit le numéro. |
| Y | embedded | letters | Lumajang | Jawa Timur | oui | Caractère de série associé au préfixe N. Désigne le district et se trouve au début de la série qui suit le numéro. |
| Z | embedded | letters | Lumajang | Jawa Timur | oui | Caractère de série associé au préfixe N. Désigne le district et se trouve au début de la série qui suit le numéro. |
| A | embedded | letters | Bondowoso | Jawa Timur | oui | Caractère de série associé au préfixe P. Désigne le district et se trouve au début de la série qui suit le numéro. |
| B | embedded | letters | Bondowoso | Jawa Timur | oui | Caractère de série associé au préfixe P. Désigne le district et se trouve au début de la série qui suit le numéro. |
| C | embedded | letters | Bondowoso | Jawa Timur | oui | Caractère de série associé au préfixe P. Désigne le district et se trouve au début de la série qui suit le numéro. |
| D | embedded | letters | Situbondo | Jawa Timur | oui | Caractère de série associé au préfixe P. Désigne le district et se trouve au début de la série qui suit le numéro. |
| E | embedded | letters | Situbondo | Jawa Timur | oui | Caractère de série associé au préfixe P. Désigne le district et se trouve au début de la série qui suit le numéro. |
| F | embedded | letters | Situbondo | Jawa Timur | oui | Caractère de série associé au préfixe P. Désigne le district et se trouve au début de la série qui suit le numéro. |
| G | embedded | letters | Jember | Jawa Timur | oui | Caractère de série associé au préfixe P. Désigne le district et se trouve au début de la série qui suit le numéro. |
| H | embedded | letters | Jember | Jawa Timur | oui | Caractère de série associé au préfixe P. Désigne le district et se trouve au début de la série qui suit le numéro. |
| I | embedded | letters | Jember | Jawa Timur | oui | Caractère de série associé au préfixe P. Désigne le district et se trouve au début de la série qui suit le numéro. |
| J | embedded | letters | Jember | Jawa Timur | oui | Caractère de série associé au préfixe P. Désigne le district et se trouve au début de la série qui suit le numéro. |
| K | embedded | letters | Jember | Jawa Timur | oui | Caractère de série associé au préfixe P. Désigne le district et se trouve au début de la série qui suit le numéro. Attesté dans le tableau uniquement pour les motos. |
| L | embedded | letters | Jember | Jawa Timur | oui | Caractère de série associé au préfixe P. Désigne le district et se trouve au début de la série qui suit le numéro. Attesté dans le tableau uniquement pour les motos. |
| M | embedded | letters | Jember | Jawa Timur | oui | Caractère de série associé au préfixe P. Désigne le district et se trouve au début de la série qui suit le numéro. Attesté dans le tableau uniquement pour les motos. |
| N | embedded | letters | Jember | Jawa Timur | oui | Caractère de série associé au préfixe P. Désigne le district et se trouve au début de la série qui suit le numéro. Attesté dans le tableau uniquement pour les motos. |
| O | embedded | letters | Jember | Jawa Timur | oui | Caractère de série associé au préfixe P. Désigne le district et se trouve au début de la série qui suit le numéro. Attesté dans le tableau uniquement pour les motos. |
| P | embedded | letters | Jember | Jawa Timur | oui | Caractère de série associé au préfixe P. Désigne le district et se trouve au début de la série qui suit le numéro. Attesté dans le tableau uniquement pour les motos. |
| Q | embedded | letters | Banyuwangi | Jawa Timur | oui | Caractère de série associé au préfixe P. Désigne le district et se trouve au début de la série qui suit le numéro. |
| R | embedded | letters | Banyuwangi | Jawa Timur | oui | Caractère de série associé au préfixe P. Désigne le district et se trouve au début de la série qui suit le numéro. |
| S | embedded | letters | Banyuwangi | Jawa Timur | oui | Caractère de série associé au préfixe P. Désigne le district et se trouve au début de la série qui suit le numéro. |
| T | embedded | letters | Banyuwangi | Jawa Timur | oui | Caractère de série associé au préfixe P. Désigne le district et se trouve au début de la série qui suit le numéro. |
| U | embedded | letters | Banyuwangi | Jawa Timur | oui | Caractère de série associé au préfixe P. Désigne le district et se trouve au début de la série qui suit le numéro. Attesté dans le tableau uniquement pour les motos. |
| V | embedded | letters | Banyuwangi | Jawa Timur | oui | Caractère de série associé au préfixe P. Désigne le district et se trouve au début de la série qui suit le numéro. Attesté dans le tableau uniquement pour les motos. |
| W | embedded | letters | Banyuwangi | Jawa Timur | oui | Caractère de série associé au préfixe P. Désigne le district et se trouve au début de la série qui suit le numéro. Attesté dans le tableau uniquement pour les motos. |
| X | embedded | letters | Banyuwangi | Jawa Timur | oui | Caractère de série associé au préfixe P. Désigne le district et se trouve au début de la série qui suit le numéro. Attesté dans le tableau uniquement pour les motos. |
| Y | embedded | letters | Banyuwangi | Jawa Timur | oui | Caractère de série associé au préfixe P. Désigne le district et se trouve au début de la série qui suit le numéro. Attesté dans le tableau uniquement pour les motos. |
| Z | embedded | letters | Banyuwangi | Jawa Timur | oui | Caractère de série associé au préfixe P. Désigne le district et se trouve au début de la série qui suit le numéro. Attesté dans le tableau uniquement pour les motos. |
| A | embedded | letters | Kota Jayapura | Papua | oui | Caractère de série associé au préfixe PA. Désigne le district et se trouve au début de la série qui suit le numéro. |
| C | embedded | letters | Biak Numfor | Papua | oui | Caractère de série associé au préfixe PA. Désigne le district et se trouve au début de la série qui suit le numéro. |
| F | embedded | letters | Kota Jayapura | Papua | oui | Caractère de série associé au préfixe PA. Désigne le district et se trouve au début de la série qui suit le numéro. |
| J | embedded | letters | Jayapura | Papua | oui | Caractère de série associé au préfixe PA. Désigne le district et se trouve au début de la série qui suit le numéro. |
| L | embedded | letters | Kepulauan Yapen | Papua | oui | Caractère de série associé au préfixe PA. Désigne le district et se trouve au début de la série qui suit le numéro. |
| N | embedded | letters | Waropen | Papua | oui | Caractère de série associé au préfixe PA. Désigne le district et se trouve au début de la série qui suit le numéro. |
| Q | embedded | letters | Keerom | Papua | oui | Caractère de série associé au préfixe PA. Désigne le district et se trouve au début de la série qui suit le numéro. |
| R | embedded | letters | Kota Jayapura | Papua | oui | Caractère de série associé au préfixe PA. Désigne le district et se trouve au début de la série qui suit le numéro. |
| S | embedded | letters | Sarmi | Papua | oui | Caractère de série associé au préfixe PA. Désigne le district et se trouve au début de la série qui suit le numéro. |
| U | embedded | letters | Supiori | Papua | oui | Caractère de série associé au préfixe PA. Désigne le district et se trouve au début de la série qui suit le numéro. |
| X | embedded | letters | Mamberamo Raya | Papua | oui | Caractère de série associé au préfixe PA. Désigne le district et se trouve au début de la série qui suit le numéro. |
| B | embedded | letters | Teluk Bintuni | Papua Barat | oui | Caractère de série associé au préfixe PB. Désigne le district et se trouve au début de la série qui suit le numéro. |
| D | embedded | letters | Pegunungan Arfak | Papua Barat | oui | Caractère de série associé au préfixe PB. Désigne le district et se trouve au début de la série qui suit le numéro. |
| F | embedded | letters | Fakfak | Papua Barat | oui | Caractère de série associé au préfixe PB. Désigne le district et se trouve au début de la série qui suit le numéro. |
| G | embedded | letters | Manokwari | Papua Barat | oui | Caractère de série associé au préfixe PB. Désigne le district et se trouve au début de la série qui suit le numéro. |
| H | embedded | letters | Manokwari | Papua Barat | oui | Caractère de série associé au préfixe PB. Désigne le district et se trouve au début de la série qui suit le numéro. |
| K | embedded | letters | Kaimana | Papua Barat | oui | Caractère de série associé au préfixe PB. Désigne le district et se trouve au début de la série qui suit le numéro. |
| L | embedded | letters | Manokwari Selatan | Papua Barat | oui | Caractère de série associé au préfixe PB. Désigne le district et se trouve au début de la série qui suit le numéro. |
| M | embedded | letters | Manokwari | Papua Barat | oui | Caractère de série associé au préfixe PB. Désigne le district et se trouve au début de la série qui suit le numéro. |
| W | embedded | letters | Teluk Wondama | Papua Barat | oui | Caractère de série associé au préfixe PB. Désigne le district et se trouve au début de la série qui suit le numéro. |
| A | embedded | letters | Jayawijaya | Papua Pegunungan | oui | Caractère de série associé au préfixe PG. Désigne le district et se trouve au début de la série qui suit le numéro. |
| F | embedded | letters | Pegunungan Bintang | Papua Pegunungan | oui | Caractère de série associé au préfixe PG. Désigne le district et se trouve au début de la série qui suit le numéro. |
| J | embedded | letters | Yahukimo | Papua Pegunungan | oui | Caractère de série associé au préfixe PG. Désigne le district et se trouve au début de la série qui suit le numéro. |
| N | embedded | letters | Tolikara | Papua Pegunungan | oui | Caractère de série associé au préfixe PG. Désigne le district et se trouve au début de la série qui suit le numéro. |
| W | embedded | letters | Lanny Jaya | Papua Pegunungan | oui | Caractère de série associé au préfixe PG. Désigne le district et se trouve au début de la série qui suit le numéro. |
| X | embedded | letters | Nduga | Papua Pegunungan | oui | Caractère de série associé au préfixe PG. Désigne le district et se trouve au début de la série qui suit le numéro. |
| A | embedded | letters | Merauke | Papua Selatan | oui | Caractère de série associé au préfixe PS. Désigne le district et se trouve au début de la série qui suit le numéro. |
| V | embedded | letters | Boven Digoel | Papua Selatan | oui | Caractère de série associé au préfixe PS. Désigne le district et se trouve au début de la série qui suit le numéro. |
| A | embedded | letters | Nabire | Papua Tengah | oui | Caractère de série associé au préfixe PT. Désigne le district et se trouve au début de la série qui suit le numéro. |
| E | embedded | letters | Dogiyai | Papua Tengah | oui | Caractère de série associé au préfixe PT. Désigne le district et se trouve au début de la série qui suit le numéro. |
| K | embedded | letters | Deiyai | Papua Tengah | oui | Caractère de série associé au préfixe PT. Désigne le district et se trouve au début de la série qui suit le numéro. |
| L | embedded | letters | Mimika | Papua Tengah | oui | Caractère de série associé au préfixe PT. Désigne le district et se trouve au début de la série qui suit le numéro. |
| M | embedded | letters | Mimika | Papua Tengah | oui | Caractère de série associé au préfixe PT. Désigne le district et se trouve au début de la série qui suit le numéro. |
| N | embedded | letters | Mimika | Papua Tengah | oui | Caractère de série associé au préfixe PT. Désigne le district et se trouve au début de la série qui suit le numéro. |
| P | embedded | letters | Paniai | Papua Tengah | oui | Caractère de série associé au préfixe PT. Désigne le district et se trouve au début de la série qui suit le numéro. |
| S | embedded | letters | Puncak Jaya | Papua Tengah | oui | Caractère de série associé au préfixe PT. Désigne le district et se trouve au début de la série qui suit le numéro. |
| V | embedded | letters | Intan Jaya | Papua Tengah | oui | Caractère de série associé au préfixe PT. Désigne le district et se trouve au début de la série qui suit le numéro. |
| Y | embedded | letters | Puncak | Papua Tengah | oui | Caractère de série associé au préfixe PT. Désigne le district et se trouve au début de la série qui suit le numéro. |
| A | embedded | letters | Kota Sorong | Papua Barat Daya | oui | Caractère de série associé au préfixe PY. Désigne le district et se trouve au début de la série qui suit le numéro. |
| E | embedded | letters | Sorong | Papua Barat Daya | oui | Caractère de série associé au préfixe PY. Désigne le district et se trouve au début de la série qui suit le numéro. |
| K | embedded | letters | Raja Ampat | Papua Barat Daya | oui | Caractère de série associé au préfixe PY. Désigne le district et se trouve au début de la série qui suit le numéro. |
| M | embedded | letters | Maybrat | Papua Barat Daya | oui | Caractère de série associé au préfixe PY. Désigne le district et se trouve au début de la série qui suit le numéro. |
| Q | embedded | letters | Tambrauw | Papua Barat Daya | oui | Caractère de série associé au préfixe PY. Désigne le district et se trouve au début de la série qui suit le numéro. |
| T | embedded | letters | Sorong Selatan | Papua Barat Daya | oui | Caractère de série associé au préfixe PY. Désigne le district et se trouve au début de la série qui suit le numéro. |
| A | suffix | letters | Banyumas | Jawa Tengah | oui | Caractère de série associé au préfixe R. Désigne le district et se trouve à la fin de la série. |
| B | suffix | letters | Cilacap | Jawa Tengah | oui | Caractère de série associé au préfixe R. Désigne le district et se trouve à la fin de la série. |
| C | suffix | letters | Purbalingga | Jawa Tengah | oui | Caractère de série associé au préfixe R. Désigne le district et se trouve à la fin de la série. |
| D | suffix | letters | Banjarnegara | Jawa Tengah | oui | Caractère de série associé au préfixe R. Désigne le district et se trouve à la fin de la série. |
| E | suffix | letters | Banyumas | Jawa Tengah | oui | Caractère de série associé au préfixe R. Désigne le district et se trouve à la fin de la série. |
| F | suffix | letters | Cilacap | Jawa Tengah | oui | Caractère de série associé au préfixe R. Désigne le district et se trouve à la fin de la série. |
| G | suffix | letters | Banyumas | Jawa Tengah | oui | Caractère de série associé au préfixe R. Désigne le district et se trouve à la fin de la série. |
| H | suffix | letters | Banyumas | Jawa Tengah | oui | Caractère de série associé au préfixe R. Désigne le district et se trouve à la fin de la série. |
| I | suffix | letters | Banjarnegara | Jawa Tengah | oui | Caractère de série associé au préfixe R. Désigne le district et se trouve à la fin de la série. |
| J | suffix | letters | Banyumas | Jawa Tengah | oui | Caractère de série associé au préfixe R. Désigne le district et se trouve à la fin de la série. Attesté dans le tableau uniquement pour les motos. |
| K | suffix | letters | Cilacap | Jawa Tengah | oui | Caractère de série associé au préfixe R. Désigne le district et se trouve à la fin de la série. |
| L | suffix | letters | Purbalingga | Jawa Tengah | oui | Caractère de série associé au préfixe R. Désigne le district et se trouve à la fin de la série. |
| M | suffix | letters | Banjarnegara | Jawa Tengah | oui | Caractère de série associé au préfixe R. Désigne le district et se trouve à la fin de la série. |
| N | suffix | letters | Cilacap | Jawa Tengah | oui | Caractère de série associé au préfixe R. Désigne le district et se trouve à la fin de la série. |
| O | suffix | letters | Banjarnegara | Jawa Tengah | oui | Caractère de série associé au préfixe R. Désigne le district et se trouve à la fin de la série. |
| P | suffix | letters | Cilacap | Jawa Tengah | oui | Caractère de série associé au préfixe R. Désigne le district et se trouve à la fin de la série. Attesté dans le tableau uniquement pour les motos. |
| Q | suffix | letters | Purbalingga | Jawa Tengah | oui | Caractère de série associé au préfixe R. Désigne le district et se trouve à la fin de la série. |
| R | suffix | letters | Banyumas | Jawa Tengah | oui | Caractère de série associé au préfixe R. Désigne le district et se trouve à la fin de la série. Attesté dans le tableau uniquement pour les motos. |
| S | suffix | letters | Banyumas | Jawa Tengah | oui | Caractère de série associé au préfixe R. Désigne le district et se trouve à la fin de la série. Attesté dans le tableau uniquement pour les motos. |
| T | suffix | letters | Cilacap | Jawa Tengah | oui | Caractère de série associé au préfixe R. Désigne le district et se trouve à la fin de la série. Attesté dans le tableau uniquement pour les motos. |
| U | suffix | letters | Purbalingga | Jawa Tengah | oui | Caractère de série associé au préfixe R. Désigne le district et se trouve à la fin de la série. |
| V | suffix | letters | Purbalingga | Jawa Tengah | oui | Caractère de série associé au préfixe R. Désigne le district et se trouve à la fin de la série. Attesté dans le tableau uniquement pour les motos. |
| W | suffix | letters | Banjarnegara | Jawa Tengah | oui | Caractère de série associé au préfixe R. Désigne le district et se trouve à la fin de la série. Attesté dans le tableau uniquement pour les motos. |
| Y | suffix | letters | Banjarnegara | Jawa Tengah | oui | Caractère de série associé au préfixe R. Désigne le district et se trouve à la fin de la série. Attesté dans le tableau uniquement pour les motos. |
| Z | suffix | letters | Purbalingga | Jawa Tengah | oui | Caractère de série associé au préfixe R. Désigne le district et se trouve à la fin de la série. Attesté dans le tableau uniquement pour les motos. |
| A | embedded | letters | Bojonegoro | Jawa Timur | oui | Caractère de série associé au préfixe S. Désigne le district et se trouve au début de la série qui suit le numéro. |
| B | embedded | letters | Bojonegoro | Jawa Timur | oui | Caractère de série associé au préfixe S. Désigne le district et se trouve au début de la série qui suit le numéro. |
| C | embedded | letters | Bojonegoro | Jawa Timur | oui | Caractère de série associé au préfixe S. Désigne le district et se trouve au début de la série qui suit le numéro. |
| D | embedded | letters | Bojonegoro | Jawa Timur | oui | Caractère de série associé au préfixe S. Désigne le district et se trouve au début de la série qui suit le numéro. |
| E | embedded | letters | Tuban | Jawa Timur | oui | Caractère de série associé au préfixe S. Désigne le district et se trouve au début de la série qui suit le numéro. |
| F | embedded | letters | Tuban | Jawa Timur | oui | Caractère de série associé au préfixe S. Désigne le district et se trouve au début de la série qui suit le numéro. |
| G | embedded | letters | Tuban | Jawa Timur | oui | Caractère de série associé au préfixe S. Désigne le district et se trouve au début de la série qui suit le numéro. |
| H | embedded | letters | Tuban | Jawa Timur | oui | Caractère de série associé au préfixe S. Désigne le district et se trouve au début de la série qui suit le numéro. |
| I | embedded | letters | Tuban | Jawa Timur | oui | Caractère de série associé au préfixe S. Désigne le district et se trouve au début de la série qui suit le numéro. Attesté dans le tableau uniquement pour les motos. |
| J | embedded | letters | Lamongan | Jawa Timur | oui | Caractère de série associé au préfixe S. Désigne le district et se trouve au début de la série qui suit le numéro. |
| K | embedded | letters | Lamongan | Jawa Timur | oui | Caractère de série associé au préfixe S. Désigne le district et se trouve au début de la série qui suit le numéro. |
| L | embedded | letters | Lamongan | Jawa Timur | oui | Caractère de série associé au préfixe S. Désigne le district et se trouve au début de la série qui suit le numéro. |
| M | embedded | letters | Lamongan | Jawa Timur | oui | Caractère de série associé au préfixe S. Désigne le district et se trouve au début de la série qui suit le numéro. |
| N | embedded | letters | Kabupaten Mojokerto | Jawa Timur | oui | Caractère de série associé au préfixe S. Désigne le district et se trouve au début de la série qui suit le numéro. |
| O | embedded | letters | Jombang | Jawa Timur | oui | Caractère de série associé au préfixe S. Désigne le district et se trouve au début de la série qui suit le numéro. |
| P | embedded | letters | Kabupaten Mojokerto | Jawa Timur | oui | Caractère de série associé au préfixe S. Désigne le district et se trouve au début de la série qui suit le numéro. |
| Q | embedded | letters | Kabupaten Mojokerto | Jawa Timur | oui | Caractère de série associé au préfixe S. Désigne le district et se trouve au début de la série qui suit le numéro. |
| R | embedded | letters | Kabupaten Mojokerto | Jawa Timur | oui | Caractère de série associé au préfixe S. Désigne le district et se trouve au début de la série qui suit le numéro. |
| S | embedded | letters | Kota Mojokerto | Jawa Timur | oui | Caractère de série associé au préfixe S. Désigne le district et se trouve au début de la série qui suit le numéro. |
| T | embedded | letters | Kota Mojokerto | Jawa Timur | oui | Caractère de série associé au préfixe S. Désigne le district et se trouve au début de la série qui suit le numéro. |
| U | embedded | letters | Kota Mojokerto | Jawa Timur | oui | Caractère de série associé au préfixe S. Désigne le district et se trouve au début de la série qui suit le numéro. |
| V | embedded | letters | Kota Mojokerto | Jawa Timur | oui | Caractère de série associé au préfixe S. Désigne le district et se trouve au début de la série qui suit le numéro. |
| W | embedded | letters | Jombang | Jawa Timur | oui | Caractère de série associé au préfixe S. Désigne le district et se trouve au début de la série qui suit le numéro. |
| X | embedded | letters | Jombang | Jawa Timur | oui | Caractère de série associé au préfixe S. Désigne le district et se trouve au début de la série qui suit le numéro. |
| Y | embedded | letters | Jombang | Jawa Timur | oui | Caractère de série associé au préfixe S. Désigne le district et se trouve au début de la série qui suit le numéro. |
| Z | embedded | letters | Jombang | Jawa Timur | oui | Caractère de série associé au préfixe S. Désigne le district et se trouve au début de la série qui suit le numéro. Attesté dans le tableau uniquement pour les motos. |
| A | embedded | letters | Purwakarta | Jawa Barat | oui | Caractère de série associé au préfixe T. Désigne le district et se trouve au début de la série qui suit le numéro. |
| B | embedded | letters | Purwakarta | Jawa Barat | oui | Caractère de série associé au préfixe T. Désigne le district et se trouve au début de la série qui suit le numéro. |
| C | embedded | letters | Purwakarta | Jawa Barat | oui | Caractère de série associé au préfixe T. Désigne le district et se trouve au début de la série qui suit le numéro. |
| D | embedded | letters | Karawang | Jawa Barat | oui | Caractère de série associé au préfixe T. Désigne le district et se trouve au début de la série qui suit le numéro. |
| E | embedded | letters | Karawang | Jawa Barat | oui | Caractère de série associé au préfixe T. Désigne le district et se trouve au début de la série qui suit le numéro. |
| F | embedded | letters | Karawang | Jawa Barat | oui | Caractère de série associé au préfixe T. Désigne le district et se trouve au début de la série qui suit le numéro. |
| G | embedded | letters | Karawang | Jawa Barat | oui | Caractère de série associé au préfixe T. Désigne le district et se trouve au début de la série qui suit le numéro. |
| H | embedded | letters | Karawang | Jawa Barat | oui | Caractère de série associé au préfixe T. Désigne le district et se trouve au début de la série qui suit le numéro. Attesté dans le tableau uniquement pour les motos. |
| I | embedded | letters | Purwakarta | Jawa Barat | oui | Caractère de série associé au préfixe T. Désigne le district et se trouve au début de la série qui suit le numéro. |
| J | embedded | letters | Purwakarta | Jawa Barat | oui | Caractère de série associé au préfixe T. Désigne le district et se trouve au début de la série qui suit le numéro. Attesté dans le tableau uniquement pour les motos. |
| K | embedded | letters | Karawang | Jawa Barat | oui | Caractère de série associé au préfixe T. Désigne le district et se trouve au début de la série qui suit le numéro. Attesté dans le tableau uniquement pour les motos. |
| L | embedded | letters | Karawang | Jawa Barat | oui | Caractère de série associé au préfixe T. Désigne le district et se trouve au début de la série qui suit le numéro. Attesté dans le tableau uniquement pour les motos. |
| M | embedded | letters | Karawang | Jawa Barat | oui | Caractère de série associé au préfixe T. Désigne le district et se trouve au début de la série qui suit le numéro. Attesté dans le tableau uniquement pour les motos. |
| N | embedded | letters | Karawang | Jawa Barat | oui | Caractère de série associé au préfixe T. Désigne le district et se trouve au début de la série qui suit le numéro. Attesté dans le tableau uniquement pour les motos. |
| O | embedded | letters | Karawang | Jawa Barat | oui | Caractère de série associé au préfixe T. Désigne le district et se trouve au début de la série qui suit le numéro. Attesté dans le tableau uniquement pour les motos. |
| P | embedded | letters | Karawang | Jawa Barat | oui | Caractère de série associé au préfixe T. Désigne le district et se trouve au début de la série qui suit le numéro. Attesté dans le tableau uniquement pour les motos. |
| Q | embedded | letters | Karawang | Jawa Barat | oui | Caractère de série associé au préfixe T. Désigne le district et se trouve au début de la série qui suit le numéro. Attesté dans le tableau uniquement pour les motos. |
| R | embedded | letters | Karawang | Jawa Barat | oui | Caractère de série associé au préfixe T. Désigne le district et se trouve au début de la série qui suit le numéro. Attesté dans le tableau uniquement pour les motos. |
| S | embedded | letters | Karawang | Jawa Barat | oui | Caractère de série associé au préfixe T. Désigne le district et se trouve au début de la série qui suit le numéro. Attesté dans le tableau uniquement pour les motos. |
| T | embedded | letters | Subang | Jawa Barat | oui | Caractère de série associé au préfixe T. Désigne le district et se trouve au début de la série qui suit le numéro. |
| U | embedded | letters | Subang | Jawa Barat | oui | Caractère de série associé au préfixe T. Désigne le district et se trouve au début de la série qui suit le numéro. |
| V | embedded | letters | Subang | Jawa Barat | oui | Caractère de série associé au préfixe T. Désigne le district et se trouve au début de la série qui suit le numéro. |
| W | embedded | letters | Subang | Jawa Barat | oui | Caractère de série associé au préfixe T. Désigne le district et se trouve au début de la série qui suit le numéro. |
| X | embedded | letters | Subang | Jawa Barat | oui | Caractère de série associé au préfixe T. Désigne le district et se trouve au début de la série qui suit le numéro. Attesté dans le tableau uniquement pour les motos. |
| Y | embedded | letters | Subang | Jawa Barat | oui | Caractère de série associé au préfixe T. Désigne le district et se trouve au début de la série qui suit le numéro. Attesté dans le tableau uniquement pour les motos. |
| Z | embedded | letters | Subang | Jawa Barat | oui | Caractère de série associé au préfixe T. Désigne le district et se trouve au début de la série qui suit le numéro. Attesté dans le tableau uniquement pour les motos. |
| A | embedded | letters | Gresik | Jawa Timur | oui | Caractère de série associé au préfixe W. Désigne le district et se trouve au début de la série qui suit le numéro. |
| B | embedded | letters | Gresik | Jawa Timur | oui | Caractère de série associé au préfixe W. Désigne le district et se trouve au début de la série qui suit le numéro. |
| C | embedded | letters | Gresik | Jawa Timur | oui | Caractère de série associé au préfixe W. Désigne le district et se trouve au début de la série qui suit le numéro. |
| D | embedded | letters | Gresik | Jawa Timur | oui | Caractère de série associé au préfixe W. Désigne le district et se trouve au début de la série qui suit le numéro. |
| E | embedded | letters | Gresik | Jawa Timur | oui | Caractère de série associé au préfixe W. Désigne le district et se trouve au début de la série qui suit le numéro. Attesté dans le tableau uniquement pour les motos. |
| F | embedded | letters | Gresik | Jawa Timur | oui | Caractère de série associé au préfixe W. Désigne le district et se trouve au début de la série qui suit le numéro. Attesté dans le tableau uniquement pour les motos. |
| G | embedded | letters | Gresik | Jawa Timur | oui | Caractère de série associé au préfixe W. Désigne le district et se trouve au début de la série qui suit le numéro. Attesté dans le tableau uniquement pour les motos. |
| H | embedded | letters | Gresik | Jawa Timur | oui | Caractère de série associé au préfixe W. Désigne le district et se trouve au début de la série qui suit le numéro. Attesté dans le tableau uniquement pour les motos. |
| I | embedded | letters | Gresik | Jawa Timur | oui | Caractère de série associé au préfixe W. Désigne le district et se trouve au début de la série qui suit le numéro. Attesté dans le tableau uniquement pour les motos. |
| J | embedded | letters | Gresik | Jawa Timur | oui | Caractère de série associé au préfixe W. Désigne le district et se trouve au début de la série qui suit le numéro. Attesté dans le tableau uniquement pour les motos. |
| K | embedded | letters | Gresik | Jawa Timur | oui | Caractère de série associé au préfixe W. Désigne le district et se trouve au début de la série qui suit le numéro. Attesté dans le tableau uniquement pour les motos. |
| L | embedded | letters | Gresik | Jawa Timur | oui | Caractère de série associé au préfixe W. Désigne le district et se trouve au début de la série qui suit le numéro. Attesté dans le tableau uniquement pour les motos. |
| M | embedded | letters | Gresik | Jawa Timur | oui | Caractère de série associé au préfixe W. Désigne le district et se trouve au début de la série qui suit le numéro. Attesté dans le tableau uniquement pour les motos. |
| N | embedded | letters | Sidoarjo | Jawa Timur | oui | Caractère de série associé au préfixe W. Désigne le district et se trouve au début de la série qui suit le numéro. |
| O | embedded | letters | Sidoarjo | Jawa Timur | oui | Caractère de série associé au préfixe W. Désigne le district et se trouve au début de la série qui suit le numéro. |
| P | embedded | letters | Sidoarjo | Jawa Timur | oui | Caractère de série associé au préfixe W. Désigne le district et se trouve au début de la série qui suit le numéro. |
| Q | embedded | letters | Sidoarjo | Jawa Timur | oui | Caractère de série associé au préfixe W. Désigne le district et se trouve au début de la série qui suit le numéro. |
| R | embedded | letters | Sidoarjo | Jawa Timur | oui | Caractère de série associé au préfixe W. Désigne le district et se trouve au début de la série qui suit le numéro. Attesté dans le tableau uniquement pour les motos. |
| S | embedded | letters | Sidoarjo | Jawa Timur | oui | Caractère de série associé au préfixe W. Désigne le district et se trouve au début de la série qui suit le numéro. Attesté dans le tableau uniquement pour les motos. |
| T | embedded | letters | Sidoarjo | Jawa Timur | oui | Caractère de série associé au préfixe W. Désigne le district et se trouve au début de la série qui suit le numéro. Attesté dans le tableau uniquement pour les motos. |
| U | embedded | letters | Sidoarjo | Jawa Timur | oui | Caractère de série associé au préfixe W. Désigne le district et se trouve au début de la série qui suit le numéro. Attesté dans le tableau uniquement pour les motos. |
| V | embedded | letters | Sidoarjo | Jawa Timur | oui | Caractère de série associé au préfixe W. Désigne le district et se trouve au début de la série qui suit le numéro. Attesté dans le tableau uniquement pour les motos. |
| W | embedded | letters | Sidoarjo | Jawa Timur | oui | Caractère de série associé au préfixe W. Désigne le district et se trouve au début de la série qui suit le numéro. Attesté dans le tableau uniquement pour les motos. |
| X | embedded | letters | Sidoarjo | Jawa Timur | oui | Caractère de série associé au préfixe W. Désigne le district et se trouve au début de la série qui suit le numéro. Attesté dans le tableau uniquement pour les motos. |
| Y | embedded | letters | Sidoarjo | Jawa Timur | oui | Caractère de série associé au préfixe W. Désigne le district et se trouve au début de la série qui suit le numéro. Attesté dans le tableau uniquement pour les motos. |
| Z | embedded | letters | Sidoarjo | Jawa Timur | oui | Caractère de série associé au préfixe W. Désigne le district et se trouve au début de la série qui suit le numéro. Attesté dans le tableau uniquement pour les motos. |
| A | embedded | letters | Sumedang | Jawa Barat | oui | Caractère de série associé au préfixe Z. Désigne le district et se trouve au début de la série qui suit le numéro. |
| B | embedded | letters | Sumedang | Jawa Barat | oui | Caractère de série associé au préfixe Z. Désigne le district et se trouve au début de la série qui suit le numéro. |
| C | embedded | letters | Sumedang | Jawa Barat | oui | Caractère de série associé au préfixe Z. Désigne le district et se trouve au début de la série qui suit le numéro. |
| D | embedded | letters | Garut | Jawa Barat | oui | Caractère de série associé au préfixe Z. Désigne le district et se trouve au début de la série qui suit le numéro. |
| E | embedded | letters | Garut | Jawa Barat | oui | Caractère de série associé au préfixe Z. Désigne le district et se trouve au début de la série qui suit le numéro. |
| F | embedded | letters | Garut | Jawa Barat | oui | Caractère de série associé au préfixe Z. Désigne le district et se trouve au début de la série qui suit le numéro. |
| G | embedded | letters | Garut | Jawa Barat | oui | Caractère de série associé au préfixe Z. Désigne le district et se trouve au début de la série qui suit le numéro. |
| H | embedded | letters | Kota Tasikmalaya | Jawa Barat | oui | Caractère de série associé au préfixe Z. Désigne le district et se trouve au début de la série qui suit le numéro. |
| I | embedded | letters | Kota Tasikmalaya | Jawa Barat | oui | Caractère de série associé au préfixe Z. Désigne le district et se trouve au début de la série qui suit le numéro. |
| J | embedded | letters | Kota Tasikmalaya | Jawa Barat | oui | Caractère de série associé au préfixe Z. Désigne le district et se trouve au début de la série qui suit le numéro. |
| K | embedded | letters | Kota Tasikmalaya | Jawa Barat | oui | Caractère de série associé au préfixe Z. Désigne le district et se trouve au début de la série qui suit le numéro. |
| L | embedded | letters | Kota Tasikmalaya | Jawa Barat | oui | Caractère de série associé au préfixe Z. Désigne le district et se trouve au début de la série qui suit le numéro. Attesté dans le tableau uniquement pour les motos. |
| M | embedded | letters | Kota Tasikmalaya | Jawa Barat | oui | Caractère de série associé au préfixe Z. Désigne le district et se trouve au début de la série qui suit le numéro. Attesté dans le tableau uniquement pour les motos. |
| N | embedded | letters | Kabupaten Tasikmalaya | Jawa Barat | oui | Caractère de série associé au préfixe Z. Désigne le district et se trouve au début de la série qui suit le numéro. |
| O | embedded | letters | Kabupaten Tasikmalaya | Jawa Barat | oui | Caractère de série associé au préfixe Z. Désigne le district et se trouve au début de la série qui suit le numéro. |
| P | embedded | letters | Kabupaten Tasikmalaya | Jawa Barat | oui | Caractère de série associé au préfixe Z. Désigne le district et se trouve au début de la série qui suit le numéro. |
| Q | embedded | letters | Kabupaten Tasikmalaya | Jawa Barat | oui | Caractère de série associé au préfixe Z. Désigne le district et se trouve au début de la série qui suit le numéro. |
| R | embedded | letters | Kabupaten Tasikmalaya | Jawa Barat | oui | Caractère de série associé au préfixe Z. Désigne le district et se trouve au début de la série qui suit le numéro. Attesté dans le tableau uniquement pour les motos. |
| S | embedded | letters | Kabupaten Tasikmalaya | Jawa Barat | oui | Caractère de série associé au préfixe Z. Désigne le district et se trouve au début de la série qui suit le numéro. Attesté dans le tableau uniquement pour les motos. |
| T | embedded | letters | Ciamis | Jawa Barat | oui | Caractère de série associé au préfixe Z. Désigne le district et se trouve au début de la série qui suit le numéro. |
| U | embedded | letters | Pangandaran | Jawa Barat | oui | Caractère de série associé au préfixe Z. Désigne le district et se trouve au début de la série qui suit le numéro. |
| V | embedded | letters | Ciamis | Jawa Barat | oui | Caractère de série associé au préfixe Z. Désigne le district et se trouve au début de la série qui suit le numéro. |
| W | embedded | letters | Ciamis | Jawa Barat | oui | Caractère de série associé au préfixe Z. Désigne le district et se trouve au début de la série qui suit le numéro. |
| X | embedded | letters | Kota Banjar | Jawa Barat | oui | Caractère de série associé au préfixe Z. Désigne le district et se trouve au début de la série qui suit le numéro. |
| Y | embedded | letters | Kota Banjar | Jawa Barat | oui | Caractère de série associé au préfixe Z. Désigne le district et se trouve au début de la série qui suit le numéro. |
| Z | embedded | letters | Kota Banjar | Jawa Barat | oui | Caractère de série associé au préfixe Z. Désigne le district et se trouve au début de la série qui suit le numéro. |
| BR | prefix | letters | Kalimantan Barat | Indonesien | non | Historique ; remplacé par KB. |
| DF | prefix | letters | Timor Timur | Indonesien | non | Historique 1976–1999, pendant l'occupation indonésienne. L'annexion n'était pas reconnue internationalement ; le territoire est aujourd'hui le Timor-Leste. |
| DS | prefix | letters | Papua und Papua Barat | Indonesien | non | Historique : Papua jusqu'en juillet 2016 et Papua Barat jusqu'en mai 2013. |
| BP | prefix | letters | Belitung | Hindia Belanda | non | Historique : dans la liste de 1917, BP désigne Belitung. Aujourd'hui, BP correspond à Kepulauan Riau. |
| SB | prefix | letters | Kota Surabaya | Jawa Timur | oui | Véhicules non motorisés, becak. Exemple SB 4728 AA. Délivrance par la ville, et non par le Korlantas. |
| YB | prefix | letters | Daerah Istimewa Yogyakarta | Indonesien | oui | Véhicules non motorisés, becak. Exemple YB 0886 KTB. |
| YK | prefix | letters | Daerah Istimewa Yogyakarta | Indonesien | oui | Véhicules non motorisés, calèche. Exemple YK 0255 KTB. |
| KS | prefix | letters | Kota Surakarta | Jawa Tengah | oui | Véhicules non motorisés, becak. Exemple KS 001. |
| BS | suffix | letters | Kota Banjarmasin | Kalimantan Selatan | oui | Véhicules non motorisés, becak. Figure uniquement à la fin, exemple DA 100 BS. |
