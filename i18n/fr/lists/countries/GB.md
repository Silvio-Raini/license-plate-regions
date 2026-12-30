# Royaume-Uni (GB)

- Continent : Europe
- Entrées : 471 (441 actives, 30 inactives)
- Données : [`GB.json`](../../data/countries/GB.json)
- Notes : [`GB.md`](../../notes/GB.md)
- Sources : [`GB.md`](../../sources/GB.md)

## Informations complémentaires

# GB (Grande-Bretagne et Irlande du Nord)

471 entrées : 441 actives, 30 historiques.

## Grande-Bretagne (433 codes actuels + 4 historiques)
- Format depuis septembre 2001 : `AB12 CDE`. Les deux premières lettres indiquent la région et le district d'immatriculation (`prefix`), le nombre indique la période et le reste est aléatoire.
- L'affectation suit la notice INF104 de la DVLA (section 05). `region_name` = lieu selon la DVLA, `parent_region` = région de la lettre initiale (K n'a pas de nom).
- Les bureaux de la DVLA ont été fermés en 2013 ; les codes continuent de servir d'indication régionale.
- Non attribués et donc non inclus : FO, FU, NF, MN (réservé à Isle of Man). I, Q et Z n'apparaissent jamais dans les codes.
- 21 codes sont réservés exclusivement aux ventes spéciales de la DVLA (signalés dans `notes` ; source non officielle).
- TF, TJ, TK, TN : uniquement la période 07 (2007), `is_active: false`. TN est attesté par la BBC, TF/TJ/TK uniquement par Wikipédia.
- SU : INF104 l'affecte à Aberdeen, Wikipédia le répertorie comme code de vente spéciale.
- YU : INF104 l'affecte à Beverley, le tableau de Wikipédia à Sheffield. INF104 a été retenu.

## Irlande du Nord (34 codes)
- Format `ABZ 1234` : les lettres 2 et 3 indiquent le comté ou la ville (`embedded`), la première est une lettre de série. Formes plus anciennes : `XZ 1234` et `1234 XZ`.
- Actif = série actuellement attribuée : IG, MZ, RZ, SZ, VI, VZ, XZ, YZ (Wikipédia, état en novembre 2026). Toutes les autres sont closes. Les plaques peuvent toujours être transférées.
- TZ, UZ, WZ : répertoriés sous Belfast. La réaffectation intervenue en 2025 selon Wikipédia (Downpatrick, Ballymena, Armagh) n'est pas attestée officiellement.
- Aucune liste officielle des codes NI n'a été trouvée. Attestés par Wikipédia et oldclassiccar.co.uk (IG et VI : Wikipédia et d'autres sites spécialisés).

## Non inclus / lacunes
- Codes britanniques des systèmes antérieurs à 2001 (sans date, suffixe, préfixe), encore présents sur les véhicules anciens. La mission portait sur le système actuel ; ils peuvent être fournis ultérieurement.
- Codes spéciaux sans lien géographique : XA–XF (exportation), Q, LTZ en tant que série distincte, QNI.
- TP07 a été signalé, mais n'est pas attesté et est absent.

## Sources

# Sources GB

- https://assets.publishing.service.gov.uk/media/6694e379fc8e12ac3edafc60/inf104-vehicle-registration-numbers-and-number-plates.pdf
- https://www.gov.uk/government/publications/vehicle-registration-numbers-and-number-plates
- https://en.wikipedia.org/wiki/Vehicle_registration_plates_of_the_United_Kingdom
- https://en.wikipedia.org/wiki/Vehicle_registration_plates_of_Northern_Ireland
- https://ukvehicleaudit.co.uk/number-plates/area-codes
- https://diamondgeezer.blogspot.com/2025/10/numberplate-update.html
- http://news.bbc.co.uk/2/hi/uk_news/scotland/edinburgh_and_east/6897494.stm
- https://www.privateplates.co.uk/guides/number-plate-area-codes
- https://www.privateplates.co.uk/number-plates/ni
- https://www.irishtimes.com/life-and-style/motors/il-plates-bow-out-after-a-century-1.1137733
- https://www.acereg.com/articles/ni-county-codes-in-alphabetical-order
- https://www.oldclassiccar.co.uk/registrations/az.htm
- https://www.oldclassiccar.co.uk/registrations/bz.htm
- https://www.oldclassiccar.co.uk/registrations/cz.htm
- https://www.oldclassiccar.co.uk/registrations/dz.htm
- https://www.oldclassiccar.co.uk/registrations/ez.htm
- https://www.oldclassiccar.co.uk/registrations/fz.htm
- https://www.oldclassiccar.co.uk/registrations/gz.htm
- https://www.oldclassiccar.co.uk/registrations/hz.htm
- https://www.oldclassiccar.co.uk/registrations/ia.htm
- https://www.oldclassiccar.co.uk/registrations/ib.htm
- https://www.oldclassiccar.co.uk/registrations/ij.htm
- https://www.oldclassiccar.co.uk/registrations/il.htm
- https://www.oldclassiccar.co.uk/registrations/iw.htm
- https://www.oldclassiccar.co.uk/registrations/ji.htm
- https://www.oldclassiccar.co.uk/registrations/jz.htm
- https://www.oldclassiccar.co.uk/registrations/kz.htm
- https://www.oldclassiccar.co.uk/registrations/lz.htm
- https://www.oldclassiccar.co.uk/registrations/mz.htm
- https://www.oldclassiccar.co.uk/registrations/nz.htm
- https://www.oldclassiccar.co.uk/registrations/oi.htm
- https://www.oldclassiccar.co.uk/registrations/oz.htm
- https://www.oldclassiccar.co.uk/registrations/pz.htm
- https://www.oldclassiccar.co.uk/registrations/rz.htm
- https://www.oldclassiccar.co.uk/registrations/sz.htm
- https://www.oldclassiccar.co.uk/registrations/tz.htm
- https://www.oldclassiccar.co.uk/registrations/ui.htm
- https://www.oldclassiccar.co.uk/registrations/uz.htm
- https://www.oldclassiccar.co.uk/registrations/vz.htm
- https://www.oldclassiccar.co.uk/registrations/wz.htm
- https://www.oldclassiccar.co.uk/registrations/xi.htm
- https://www.oldclassiccar.co.uk/registrations/xz.htm
- https://www.oldclassiccar.co.uk/registrations/yz.htm

## Codes d'immatriculation

| Code | Position | Type | Région | Région de rattachement | Actif | Notes |
| --- | --- | --- | --- | --- | --- | --- |
| AA | prefix | letters | Peterborough | Anglia | oui | Système actuel depuis septembre 2001 (p. ex. AA26 ABC). |
| AB | prefix | letters | Peterborough | Anglia | oui | Système actuel depuis septembre 2001 (p. ex. AB26 ABC). |
| AC | prefix | letters | Peterborough | Anglia | oui | Système actuel depuis septembre 2001 (p. ex. AC26 ABC). |
| AD | prefix | letters | Peterborough | Anglia | oui | Système actuel depuis septembre 2001 (p. ex. AD26 ABC). |
| AE | prefix | letters | Peterborough | Anglia | oui | Système actuel depuis septembre 2001 (p. ex. AE26 ABC). |
| AF | prefix | letters | Peterborough | Anglia | oui | Système actuel depuis septembre 2001 (p. ex. AF26 ABC). |
| AG | prefix | letters | Peterborough | Anglia | oui | Système actuel depuis septembre 2001 (p. ex. AG26 ABC). |
| AH | prefix | letters | Peterborough | Anglia | oui | Système actuel depuis septembre 2001 (p. ex. AH26 ABC). Non attribué aux concessionnaires par la voie ordinaire, mais réservé à la vente spéciale de la DVLA (plaques personnalisées). |
| AJ | prefix | letters | Peterborough | Anglia | oui | Système actuel depuis septembre 2001 (p. ex. AJ26 ABC). |
| AK | prefix | letters | Peterborough | Anglia | oui | Système actuel depuis septembre 2001 (p. ex. AK26 ABC). |
| AL | prefix | letters | Peterborough | Anglia | oui | Système actuel depuis septembre 2001 (p. ex. AL26 ABC). Non attribué aux concessionnaires par la voie ordinaire, mais réservé à la vente spéciale de la DVLA (plaques personnalisées). |
| AM | prefix | letters | Peterborough | Anglia | oui | Système actuel depuis septembre 2001 (p. ex. AM26 ABC). |
| AN | prefix | letters | Peterborough | Anglia | oui | Système actuel depuis septembre 2001 (p. ex. AN26 ABC). |
| AO | prefix | letters | Norwich | Anglia | oui | Système actuel depuis septembre 2001 (p. ex. AO26 ABC). |
| AP | prefix | letters | Norwich | Anglia | oui | Système actuel depuis septembre 2001 (p. ex. AP26 ABC). |
| AR | prefix | letters | Norwich | Anglia | oui | Système actuel depuis septembre 2001 (p. ex. AR26 ABC). |
| AS | prefix | letters | Norwich | Anglia | oui | Système actuel depuis septembre 2001 (p. ex. AS26 ABC). |
| AT | prefix | letters | Norwich | Anglia | oui | Système actuel depuis septembre 2001 (p. ex. AT26 ABC). |
| AU | prefix | letters | Norwich | Anglia | oui | Système actuel depuis septembre 2001 (p. ex. AU26 ABC). |
| AV | prefix | letters | Ipswich | Anglia | oui | Système actuel depuis septembre 2001 (p. ex. AV26 ABC). |
| AW | prefix | letters | Ipswich | Anglia | oui | Système actuel depuis septembre 2001 (p. ex. AW26 ABC). |
| AX | prefix | letters | Ipswich | Anglia | oui | Système actuel depuis septembre 2001 (p. ex. AX26 ABC). |
| AY | prefix | letters | Ipswich | Anglia | oui | Système actuel depuis septembre 2001 (p. ex. AY26 ABC). |
| BA | prefix | letters | Birmingham | Birmingham | oui | Système actuel depuis septembre 2001 (p. ex. BA26 ABC). |
| BB | prefix | letters | Birmingham | Birmingham | oui | Système actuel depuis septembre 2001 (p. ex. BB26 ABC). |
| BC | prefix | letters | Birmingham | Birmingham | oui | Système actuel depuis septembre 2001 (p. ex. BC26 ABC). |
| BD | prefix | letters | Birmingham | Birmingham | oui | Système actuel depuis septembre 2001 (p. ex. BD26 ABC). |
| BE | prefix | letters | Birmingham | Birmingham | oui | Système actuel depuis septembre 2001 (p. ex. BE26 ABC). |
| BF | prefix | letters | Birmingham | Birmingham | oui | Système actuel depuis septembre 2001 (p. ex. BF26 ABC). |
| BG | prefix | letters | Birmingham | Birmingham | oui | Système actuel depuis septembre 2001 (p. ex. BG26 ABC). |
| BH | prefix | letters | Birmingham | Birmingham | oui | Système actuel depuis septembre 2001 (p. ex. BH26 ABC). |
| BJ | prefix | letters | Birmingham | Birmingham | oui | Système actuel depuis septembre 2001 (p. ex. BJ26 ABC). |
| BK | prefix | letters | Birmingham | Birmingham | oui | Système actuel depuis septembre 2001 (p. ex. BK26 ABC). |
| BL | prefix | letters | Birmingham | Birmingham | oui | Système actuel depuis septembre 2001 (p. ex. BL26 ABC). |
| BM | prefix | letters | Birmingham | Birmingham | oui | Système actuel depuis septembre 2001 (p. ex. BM26 ABC). |
| BN | prefix | letters | Birmingham | Birmingham | oui | Système actuel depuis septembre 2001 (p. ex. BN26 ABC). |
| BO | prefix | letters | Birmingham | Birmingham | oui | Système actuel depuis septembre 2001 (p. ex. BO26 ABC). |
| BP | prefix | letters | Birmingham | Birmingham | oui | Système actuel depuis septembre 2001 (p. ex. BP26 ABC). |
| BR | prefix | letters | Birmingham | Birmingham | oui | Système actuel depuis septembre 2001 (p. ex. BR26 ABC). |
| BS | prefix | letters | Birmingham | Birmingham | oui | Système actuel depuis septembre 2001 (p. ex. BS26 ABC). |
| BT | prefix | letters | Birmingham | Birmingham | oui | Système actuel depuis septembre 2001 (p. ex. BT26 ABC). |
| BU | prefix | letters | Birmingham | Birmingham | oui | Système actuel depuis septembre 2001 (p. ex. BU26 ABC). |
| BV | prefix | letters | Birmingham | Birmingham | oui | Système actuel depuis septembre 2001 (p. ex. BV26 ABC). |
| BW | prefix | letters | Birmingham | Birmingham | oui | Système actuel depuis septembre 2001 (p. ex. BW26 ABC). |
| BX | prefix | letters | Birmingham | Birmingham | oui | Système actuel depuis septembre 2001 (p. ex. BX26 ABC). |
| BY | prefix | letters | Birmingham | Birmingham | oui | Système actuel depuis septembre 2001 (p. ex. BY26 ABC). Non attribué aux concessionnaires par la voie ordinaire, mais réservé à la vente spéciale de la DVLA (plaques personnalisées). |
| CA | prefix | letters | Cardiff | Cymru | oui | Système actuel depuis septembre 2001 (p. ex. CA26 ABC). |
| CB | prefix | letters | Cardiff | Cymru | oui | Système actuel depuis septembre 2001 (p. ex. CB26 ABC). |
| CC | prefix | letters | Cardiff | Cymru | oui | Système actuel depuis septembre 2001 (p. ex. CC26 ABC). |
| CD | prefix | letters | Cardiff | Cymru | oui | Système actuel depuis septembre 2001 (p. ex. CD26 ABC). |
| CE | prefix | letters | Cardiff | Cymru | oui | Système actuel depuis septembre 2001 (p. ex. CE26 ABC). |
| CF | prefix | letters | Cardiff | Cymru | oui | Système actuel depuis septembre 2001 (p. ex. CF26 ABC). |
| CG | prefix | letters | Cardiff | Cymru | oui | Système actuel depuis septembre 2001 (p. ex. CG26 ABC). |
| CH | prefix | letters | Cardiff | Cymru | oui | Système actuel depuis septembre 2001 (p. ex. CH26 ABC). |
| CJ | prefix | letters | Cardiff | Cymru | oui | Système actuel depuis septembre 2001 (p. ex. CJ26 ABC). |
| CK | prefix | letters | Cardiff | Cymru | oui | Système actuel depuis septembre 2001 (p. ex. CK26 ABC). |
| CL | prefix | letters | Cardiff | Cymru | oui | Système actuel depuis septembre 2001 (p. ex. CL26 ABC). |
| CM | prefix | letters | Cardiff | Cymru | oui | Système actuel depuis septembre 2001 (p. ex. CM26 ABC). |
| CN | prefix | letters | Cardiff | Cymru | oui | Système actuel depuis septembre 2001 (p. ex. CN26 ABC). |
| CO | prefix | letters | Cardiff | Cymru | oui | Système actuel depuis septembre 2001 (p. ex. CO26 ABC). |
| CP | prefix | letters | Swansea | Cymru | oui | Système actuel depuis septembre 2001 (p. ex. CP26 ABC). |
| CR | prefix | letters | Swansea | Cymru | oui | Système actuel depuis septembre 2001 (p. ex. CR26 ABC). |
| CS | prefix | letters | Swansea | Cymru | oui | Système actuel depuis septembre 2001 (p. ex. CS26 ABC). |
| CT | prefix | letters | Swansea | Cymru | oui | Système actuel depuis septembre 2001 (p. ex. CT26 ABC). |
| CU | prefix | letters | Swansea | Cymru | oui | Système actuel depuis septembre 2001 (p. ex. CU26 ABC). |
| CV | prefix | letters | Swansea | Cymru | oui | Système actuel depuis septembre 2001 (p. ex. CV26 ABC). |
| CW | prefix | letters | Bangor | Cymru | oui | Système actuel depuis septembre 2001 (p. ex. CW26 ABC). |
| CX | prefix | letters | Bangor | Cymru | oui | Système actuel depuis septembre 2001 (p. ex. CX26 ABC). |
| CY | prefix | letters | Bangor | Cymru | oui | Système actuel depuis septembre 2001 (p. ex. CY26 ABC). |
| DA | prefix | letters | Chester | De Deeside à Shrewsbury | oui | Système actuel depuis septembre 2001 (p. ex. DA26 ABC). |
| DB | prefix | letters | Chester | De Deeside à Shrewsbury | oui | Système actuel depuis septembre 2001 (p. ex. DB26 ABC). |
| DC | prefix | letters | Chester | De Deeside à Shrewsbury | oui | Système actuel depuis septembre 2001 (p. ex. DC26 ABC). |
| DD | prefix | letters | Chester | De Deeside à Shrewsbury | oui | Système actuel depuis septembre 2001 (p. ex. DD26 ABC). |
| DE | prefix | letters | Chester | De Deeside à Shrewsbury | oui | Système actuel depuis septembre 2001 (p. ex. DE26 ABC). |
| DF | prefix | letters | Chester | De Deeside à Shrewsbury | oui | Système actuel depuis septembre 2001 (p. ex. DF26 ABC). |
| DG | prefix | letters | Chester | De Deeside à Shrewsbury | oui | Système actuel depuis septembre 2001 (p. ex. DG26 ABC). |
| DH | prefix | letters | Chester | De Deeside à Shrewsbury | oui | Système actuel depuis septembre 2001 (p. ex. DH26 ABC). |
| DJ | prefix | letters | Chester | De Deeside à Shrewsbury | oui | Système actuel depuis septembre 2001 (p. ex. DJ26 ABC). |
| DK | prefix | letters | Chester | De Deeside à Shrewsbury | oui | Système actuel depuis septembre 2001 (p. ex. DK26 ABC). |
| DL | prefix | letters | Shrewsbury | De Deeside à Shrewsbury | oui | Système actuel depuis septembre 2001 (p. ex. DL26 ABC). |
| DM | prefix | letters | Shrewsbury | De Deeside à Shrewsbury | oui | Système actuel depuis septembre 2001 (p. ex. DM26 ABC). |
| DN | prefix | letters | Shrewsbury | De Deeside à Shrewsbury | oui | Système actuel depuis septembre 2001 (p. ex. DN26 ABC). |
| DO | prefix | letters | Shrewsbury | De Deeside à Shrewsbury | oui | Système actuel depuis septembre 2001 (p. ex. DO26 ABC). |
| DP | prefix | letters | Shrewsbury | De Deeside à Shrewsbury | oui | Système actuel depuis septembre 2001 (p. ex. DP26 ABC). |
| DR | prefix | letters | Shrewsbury | De Deeside à Shrewsbury | oui | Système actuel depuis septembre 2001 (p. ex. DR26 ABC). Non attribué aux concessionnaires par la voie ordinaire, mais réservé à la vente spéciale de la DVLA (plaques personnalisées). |
| DS | prefix | letters | Shrewsbury | De Deeside à Shrewsbury | oui | Système actuel depuis septembre 2001 (p. ex. DS26 ABC). |
| DT | prefix | letters | Shrewsbury | De Deeside à Shrewsbury | oui | Système actuel depuis septembre 2001 (p. ex. DT26 ABC). |
| DU | prefix | letters | Shrewsbury | De Deeside à Shrewsbury | oui | Système actuel depuis septembre 2001 (p. ex. DU26 ABC). |
| DV | prefix | letters | Shrewsbury | De Deeside à Shrewsbury | oui | Système actuel depuis septembre 2001 (p. ex. DV26 ABC). |
| DW | prefix | letters | Shrewsbury | De Deeside à Shrewsbury | oui | Système actuel depuis septembre 2001 (p. ex. DW26 ABC). |
| DX | prefix | letters | Shrewsbury | De Deeside à Shrewsbury | oui | Système actuel depuis septembre 2001 (p. ex. DX26 ABC). |
| DY | prefix | letters | Shrewsbury | De Deeside à Shrewsbury | oui | Système actuel depuis septembre 2001 (p. ex. DY26 ABC). |
| EA | prefix | letters | Chelmsford | Essex | oui | Système actuel depuis septembre 2001 (p. ex. EA26 ABC). |
| EB | prefix | letters | Chelmsford | Essex | oui | Système actuel depuis septembre 2001 (p. ex. EB26 ABC). |
| EC | prefix | letters | Chelmsford | Essex | oui | Système actuel depuis septembre 2001 (p. ex. EC26 ABC). |
| ED | prefix | letters | Chelmsford | Essex | oui | Système actuel depuis septembre 2001 (p. ex. ED26 ABC). Non attribué aux concessionnaires par la voie ordinaire, mais réservé à la vente spéciale de la DVLA (plaques personnalisées). |
| EE | prefix | letters | Chelmsford | Essex | oui | Système actuel depuis septembre 2001 (p. ex. EE26 ABC). |
| EF | prefix | letters | Chelmsford | Essex | oui | Système actuel depuis septembre 2001 (p. ex. EF26 ABC). |
| EG | prefix | letters | Chelmsford | Essex | oui | Système actuel depuis septembre 2001 (p. ex. EG26 ABC). |
| EH | prefix | letters | Chelmsford | Essex | oui | Système actuel depuis septembre 2001 (p. ex. EH26 ABC). Non attribué aux concessionnaires par la voie ordinaire, mais réservé à la vente spéciale de la DVLA (plaques personnalisées). |
| EJ | prefix | letters | Chelmsford | Essex | oui | Système actuel depuis septembre 2001 (p. ex. EJ26 ABC). |
| EK | prefix | letters | Chelmsford | Essex | oui | Système actuel depuis septembre 2001 (p. ex. EK26 ABC). |
| EL | prefix | letters | Chelmsford | Essex | oui | Système actuel depuis septembre 2001 (p. ex. EL26 ABC). |
| EM | prefix | letters | Chelmsford | Essex | oui | Système actuel depuis septembre 2001 (p. ex. EM26 ABC). |
| EN | prefix | letters | Chelmsford | Essex | oui | Système actuel depuis septembre 2001 (p. ex. EN26 ABC). |
| EO | prefix | letters | Chelmsford | Essex | oui | Système actuel depuis septembre 2001 (p. ex. EO26 ABC). |
| EP | prefix | letters | Chelmsford | Essex | oui | Système actuel depuis septembre 2001 (p. ex. EP26 ABC). |
| ER | prefix | letters | Chelmsford | Essex | oui | Système actuel depuis septembre 2001 (p. ex. ER26 ABC). |
| ES | prefix | letters | Chelmsford | Essex | oui | Système actuel depuis septembre 2001 (p. ex. ES26 ABC). |
| ET | prefix | letters | Chelmsford | Essex | oui | Système actuel depuis septembre 2001 (p. ex. ET26 ABC). |
| EU | prefix | letters | Chelmsford | Essex | oui | Système actuel depuis septembre 2001 (p. ex. EU26 ABC). |
| EV | prefix | letters | Chelmsford | Essex | oui | Système actuel depuis septembre 2001 (p. ex. EV26 ABC). |
| EW | prefix | letters | Chelmsford | Essex | oui | Système actuel depuis septembre 2001 (p. ex. EW26 ABC). |
| EX | prefix | letters | Chelmsford | Essex | oui | Système actuel depuis septembre 2001 (p. ex. EX26 ABC). |
| EY | prefix | letters | Chelmsford | Essex | oui | Système actuel depuis septembre 2001 (p. ex. EY26 ABC). |
| FA | prefix | letters | Nottingham | Forêt et Fens | oui | Système actuel depuis septembre 2001 (p. ex. FA26 ABC). |
| FB | prefix | letters | Nottingham | Forêt et Fens | oui | Système actuel depuis septembre 2001 (p. ex. FB26 ABC). |
| FC | prefix | letters | Nottingham | Forêt et Fens | oui | Système actuel depuis septembre 2001 (p. ex. FC26 ABC). |
| FD | prefix | letters | Nottingham | Forêt et Fens | oui | Système actuel depuis septembre 2001 (p. ex. FD26 ABC). |
| FE | prefix | letters | Nottingham | Forêt et Fens | oui | Système actuel depuis septembre 2001 (p. ex. FE26 ABC). |
| FF | prefix | letters | Nottingham | Forêt et Fens | oui | Système actuel depuis septembre 2001 (p. ex. FF26 ABC). |
| FG | prefix | letters | Nottingham | Forêt et Fens | oui | Système actuel depuis septembre 2001 (p. ex. FG26 ABC). |
| FH | prefix | letters | Nottingham | Forêt et Fens | oui | Système actuel depuis septembre 2001 (p. ex. FH26 ABC). |
| FJ | prefix | letters | Nottingham | Forêt et Fens | oui | Système actuel depuis septembre 2001 (p. ex. FJ26 ABC). |
| FK | prefix | letters | Nottingham | Forêt et Fens | oui | Système actuel depuis septembre 2001 (p. ex. FK26 ABC). |
| FL | prefix | letters | Nottingham | Forêt et Fens | oui | Système actuel depuis septembre 2001 (p. ex. FL26 ABC). |
| FM | prefix | letters | Nottingham | Forêt et Fens | oui | Système actuel depuis septembre 2001 (p. ex. FM26 ABC). |
| FN | prefix | letters | Nottingham | Forêt et Fens | oui | Système actuel depuis septembre 2001 (p. ex. FN26 ABC). |
| FP | prefix | letters | Nottingham | Forêt et Fens | oui | Système actuel depuis septembre 2001 (p. ex. FP26 ABC). |
| FR | prefix | letters | Lincoln | Forêt et Fens | oui | Système actuel depuis septembre 2001 (p. ex. FR26 ABC). |
| FS | prefix | letters | Lincoln | Forêt et Fens | oui | Système actuel depuis septembre 2001 (p. ex. FS26 ABC). |
| FT | prefix | letters | Lincoln | Forêt et Fens | oui | Système actuel depuis septembre 2001 (p. ex. FT26 ABC). |
| FV | prefix | letters | Lincoln | Forêt et Fens | oui | Système actuel depuis septembre 2001 (p. ex. FV26 ABC). |
| FW | prefix | letters | Lincoln | Forêt et Fens | oui | Système actuel depuis septembre 2001 (p. ex. FW26 ABC). |
| FX | prefix | letters | Lincoln | Forêt et Fens | oui | Système actuel depuis septembre 2001 (p. ex. FX26 ABC). |
| FY | prefix | letters | Lincoln | Forêt et Fens | oui | Système actuel depuis septembre 2001 (p. ex. FY26 ABC). |
| GA | prefix | letters | Maidstone | Jardin de l'Angleterre | oui | Système actuel depuis septembre 2001 (p. ex. GA26 ABC). |
| GB | prefix | letters | Maidstone | Jardin de l'Angleterre | oui | Système actuel depuis septembre 2001 (p. ex. GB26 ABC). |
| GC | prefix | letters | Maidstone | Jardin de l'Angleterre | oui | Système actuel depuis septembre 2001 (p. ex. GC26 ABC). |
| GD | prefix | letters | Maidstone | Jardin de l'Angleterre | oui | Système actuel depuis septembre 2001 (p. ex. GD26 ABC). |
| GE | prefix | letters | Maidstone | Jardin de l'Angleterre | oui | Système actuel depuis septembre 2001 (p. ex. GE26 ABC). |
| GF | prefix | letters | Maidstone | Jardin de l'Angleterre | oui | Système actuel depuis septembre 2001 (p. ex. GF26 ABC). |
| GG | prefix | letters | Maidstone | Jardin de l'Angleterre | oui | Système actuel depuis septembre 2001 (p. ex. GG26 ABC). |
| GH | prefix | letters | Maidstone | Jardin de l'Angleterre | oui | Système actuel depuis septembre 2001 (p. ex. GH26 ABC). |
| GJ | prefix | letters | Maidstone | Jardin de l'Angleterre | oui | Système actuel depuis septembre 2001 (p. ex. GJ26 ABC). |
| GK | prefix | letters | Maidstone | Jardin de l'Angleterre | oui | Système actuel depuis septembre 2001 (p. ex. GK26 ABC). |
| GL | prefix | letters | Maidstone | Jardin de l'Angleterre | oui | Système actuel depuis septembre 2001 (p. ex. GL26 ABC). |
| GM | prefix | letters | Maidstone | Jardin de l'Angleterre | oui | Système actuel depuis septembre 2001 (p. ex. GM26 ABC). |
| GN | prefix | letters | Maidstone | Jardin de l'Angleterre | oui | Système actuel depuis septembre 2001 (p. ex. GN26 ABC). |
| GO | prefix | letters | Maidstone | Jardin de l'Angleterre | oui | Système actuel depuis septembre 2001 (p. ex. GO26 ABC). Non attribué aux concessionnaires par la voie ordinaire, mais réservé à la vente spéciale de la DVLA (plaques personnalisées). |
| GP | prefix | letters | Brighton | Jardin de l'Angleterre | oui | Système actuel depuis septembre 2001 (p. ex. GP26 ABC). |
| GR | prefix | letters | Brighton | Jardin de l'Angleterre | oui | Système actuel depuis septembre 2001 (p. ex. GR26 ABC). |
| GS | prefix | letters | Brighton | Jardin de l'Angleterre | oui | Système actuel depuis septembre 2001 (p. ex. GS26 ABC). |
| GT | prefix | letters | Brighton | Jardin de l'Angleterre | oui | Système actuel depuis septembre 2001 (p. ex. GT26 ABC). |
| GU | prefix | letters | Brighton | Jardin de l'Angleterre | oui | Système actuel depuis septembre 2001 (p. ex. GU26 ABC). |
| GV | prefix | letters | Brighton | Jardin de l'Angleterre | oui | Système actuel depuis septembre 2001 (p. ex. GV26 ABC). |
| GW | prefix | letters | Brighton | Jardin de l'Angleterre | oui | Système actuel depuis septembre 2001 (p. ex. GW26 ABC). |
| GX | prefix | letters | Brighton | Jardin de l'Angleterre | oui | Système actuel depuis septembre 2001 (p. ex. GX26 ABC). |
| GY | prefix | letters | Brighton | Jardin de l'Angleterre | oui | Système actuel depuis septembre 2001 (p. ex. GY26 ABC). |
| HA | prefix | letters | Bournemouth | Hampshire et Dorset | oui | Système actuel depuis septembre 2001 (p. ex. HA26 ABC). |
| HB | prefix | letters | Bournemouth | Hampshire et Dorset | oui | Système actuel depuis septembre 2001 (p. ex. HB26 ABC). |
| HC | prefix | letters | Bournemouth | Hampshire et Dorset | oui | Système actuel depuis septembre 2001 (p. ex. HC26 ABC). |
| HD | prefix | letters | Bournemouth | Hampshire et Dorset | oui | Système actuel depuis septembre 2001 (p. ex. HD26 ABC). |
| HE | prefix | letters | Bournemouth | Hampshire et Dorset | oui | Système actuel depuis septembre 2001 (p. ex. HE26 ABC). |
| HF | prefix | letters | Bournemouth | Hampshire et Dorset | oui | Système actuel depuis septembre 2001 (p. ex. HF26 ABC). |
| HG | prefix | letters | Bournemouth | Hampshire et Dorset | oui | Système actuel depuis septembre 2001 (p. ex. HG26 ABC). |
| HH | prefix | letters | Bournemouth | Hampshire et Dorset | oui | Système actuel depuis septembre 2001 (p. ex. HH26 ABC). |
| HJ | prefix | letters | Bournemouth | Hampshire et Dorset | oui | Système actuel depuis septembre 2001 (p. ex. HJ26 ABC). |
| HK | prefix | letters | Portsmouth | Hampshire et Dorset | oui | Système actuel depuis septembre 2001 (p. ex. HK26 ABC). |
| HL | prefix | letters | Portsmouth | Hampshire et Dorset | oui | Système actuel depuis septembre 2001 (p. ex. HL26 ABC). |
| HM | prefix | letters | Portsmouth | Hampshire et Dorset | oui | Système actuel depuis septembre 2001 (p. ex. HM26 ABC). |
| HN | prefix | letters | Portsmouth | Hampshire et Dorset | oui | Système actuel depuis septembre 2001 (p. ex. HN26 ABC). |
| HO | prefix | letters | Portsmouth | Hampshire et Dorset | oui | Système actuel depuis septembre 2001 (p. ex. HO26 ABC). Non attribué aux concessionnaires par la voie ordinaire, mais réservé à la vente spéciale de la DVLA (plaques personnalisées). |
| HP | prefix | letters | Portsmouth | Hampshire et Dorset | oui | Système actuel depuis septembre 2001 (p. ex. HP26 ABC). |
| HR | prefix | letters | Portsmouth | Hampshire et Dorset | oui | Système actuel depuis septembre 2001 (p. ex. HR26 ABC). |
| HS | prefix | letters | Portsmouth | Hampshire et Dorset | oui | Système actuel depuis septembre 2001 (p. ex. HS26 ABC). |
| HT | prefix | letters | Portsmouth | Hampshire et Dorset | oui | Système actuel depuis septembre 2001 (p. ex. HT26 ABC). |
| HU | prefix | letters | Portsmouth | Hampshire et Dorset | oui | Système actuel depuis septembre 2001 (p. ex. HU26 ABC). |
| HV | prefix | letters | Portsmouth | Hampshire et Dorset | oui | Système actuel depuis septembre 2001 (p. ex. HV26 ABC). |
| HX | prefix | letters | Portsmouth | Hampshire et Dorset | oui | Système actuel depuis septembre 2001 (p. ex. HX26 ABC). |
| HY | prefix | letters | Portsmouth | Hampshire et Dorset | oui | Système actuel depuis septembre 2001 (p. ex. HY26 ABC). |
| HW | prefix | letters | Île de Wight | Hampshire et Dorset | oui | Système actuel depuis septembre 2001 (p. ex. HW26 ABC). Exclusivement pour les habitants d'Isle of Wight (délivré par l'intermédiaire de Portsmouth). |
| KA | prefix | letters | Borehamwood | Royaume-Uni | oui | Système actuel depuis septembre 2001 (p. ex. KA26 ABC). Il n'existe aucun nom de région officiel pour la lettre initiale K. |
| KB | prefix | letters | Borehamwood | Royaume-Uni | oui | Système actuel depuis septembre 2001 (p. ex. KB26 ABC). Il n'existe aucun nom de région officiel pour la lettre initiale K. |
| KC | prefix | letters | Borehamwood | Royaume-Uni | oui | Système actuel depuis septembre 2001 (p. ex. KC26 ABC). Il n'existe aucun nom de région officiel pour la lettre initiale K. |
| KD | prefix | letters | Borehamwood | Royaume-Uni | oui | Système actuel depuis septembre 2001 (p. ex. KD26 ABC). Il n'existe aucun nom de région officiel pour la lettre initiale K. |
| KE | prefix | letters | Borehamwood | Royaume-Uni | oui | Système actuel depuis septembre 2001 (p. ex. KE26 ABC). Il n'existe aucun nom de région officiel pour la lettre initiale K. |
| KF | prefix | letters | Borehamwood | Royaume-Uni | oui | Système actuel depuis septembre 2001 (p. ex. KF26 ABC). Il n'existe aucun nom de région officiel pour la lettre initiale K. |
| KG | prefix | letters | Borehamwood | Royaume-Uni | oui | Système actuel depuis septembre 2001 (p. ex. KG26 ABC). Il n'existe aucun nom de région officiel pour la lettre initiale K. |
| KH | prefix | letters | Borehamwood | Royaume-Uni | oui | Système actuel depuis septembre 2001 (p. ex. KH26 ABC). Il n'existe aucun nom de région officiel pour la lettre initiale K. |
| KJ | prefix | letters | Borehamwood | Royaume-Uni | oui | Système actuel depuis septembre 2001 (p. ex. KJ26 ABC). Il n'existe aucun nom de région officiel pour la lettre initiale K. |
| KK | prefix | letters | Borehamwood | Royaume-Uni | oui | Système actuel depuis septembre 2001 (p. ex. KK26 ABC). Il n'existe aucun nom de région officiel pour la lettre initiale K. |
| KL | prefix | letters | Borehamwood | Royaume-Uni | oui | Système actuel depuis septembre 2001 (p. ex. KL26 ABC). Il n'existe aucun nom de région officiel pour la lettre initiale K. |
| KM | prefix | letters | Northampton | Royaume-Uni | oui | Système actuel depuis septembre 2001 (p. ex. KM26 ABC). Il n'existe aucun nom de région officiel pour la lettre initiale K. |
| KN | prefix | letters | Northampton | Royaume-Uni | oui | Système actuel depuis septembre 2001 (p. ex. KN26 ABC). Il n'existe aucun nom de région officiel pour la lettre initiale K. |
| KO | prefix | letters | Northampton | Royaume-Uni | oui | Système actuel depuis septembre 2001 (p. ex. KO26 ABC). Il n'existe aucun nom de région officiel pour la lettre initiale K. |
| KP | prefix | letters | Northampton | Royaume-Uni | oui | Système actuel depuis septembre 2001 (p. ex. KP26 ABC). Il n'existe aucun nom de région officiel pour la lettre initiale K. |
| KR | prefix | letters | Northampton | Royaume-Uni | oui | Système actuel depuis septembre 2001 (p. ex. KR26 ABC). Il n'existe aucun nom de région officiel pour la lettre initiale K. |
| KS | prefix | letters | Northampton | Royaume-Uni | oui | Système actuel depuis septembre 2001 (p. ex. KS26 ABC). Il n'existe aucun nom de région officiel pour la lettre initiale K. |
| KT | prefix | letters | Northampton | Royaume-Uni | oui | Système actuel depuis septembre 2001 (p. ex. KT26 ABC). Il n'existe aucun nom de région officiel pour la lettre initiale K. |
| KU | prefix | letters | Northampton | Royaume-Uni | oui | Système actuel depuis septembre 2001 (p. ex. KU26 ABC). Il n'existe aucun nom de région officiel pour la lettre initiale K. |
| KV | prefix | letters | Northampton | Royaume-Uni | oui | Système actuel depuis septembre 2001 (p. ex. KV26 ABC). Il n'existe aucun nom de région officiel pour la lettre initiale K. |
| KW | prefix | letters | Northampton | Royaume-Uni | oui | Système actuel depuis septembre 2001 (p. ex. KW26 ABC). Il n'existe aucun nom de région officiel pour la lettre initiale K. |
| KX | prefix | letters | Northampton | Royaume-Uni | oui | Système actuel depuis septembre 2001 (p. ex. KX26 ABC). Il n'existe aucun nom de région officiel pour la lettre initiale K. |
| KY | prefix | letters | Northampton | Royaume-Uni | oui | Système actuel depuis septembre 2001 (p. ex. KY26 ABC). Il n'existe aucun nom de région officiel pour la lettre initiale K. |
| LA | prefix | letters | Wimbledon | London | oui | Système actuel depuis septembre 2001 (p. ex. LA26 ABC). |
| LB | prefix | letters | Wimbledon | London | oui | Système actuel depuis septembre 2001 (p. ex. LB26 ABC). |
| LC | prefix | letters | Wimbledon | London | oui | Système actuel depuis septembre 2001 (p. ex. LC26 ABC). |
| LD | prefix | letters | Wimbledon | London | oui | Système actuel depuis septembre 2001 (p. ex. LD26 ABC). |
| LE | prefix | letters | Wimbledon | London | oui | Système actuel depuis septembre 2001 (p. ex. LE26 ABC). |
| LF | prefix | letters | Wimbledon | London | oui | Système actuel depuis septembre 2001 (p. ex. LF26 ABC). |
| LG | prefix | letters | Wimbledon | London | oui | Système actuel depuis septembre 2001 (p. ex. LG26 ABC). |
| LH | prefix | letters | Wimbledon | London | oui | Système actuel depuis septembre 2001 (p. ex. LH26 ABC). |
| LJ | prefix | letters | Wimbledon | London | oui | Système actuel depuis septembre 2001 (p. ex. LJ26 ABC). |
| LK | prefix | letters | Borehamwood | London | oui | Système actuel depuis septembre 2001 (p. ex. LK26 ABC). |
| LL | prefix | letters | Borehamwood | London | oui | Système actuel depuis septembre 2001 (p. ex. LL26 ABC). |
| LM | prefix | letters | Borehamwood | London | oui | Système actuel depuis septembre 2001 (p. ex. LM26 ABC). |
| LN | prefix | letters | Borehamwood | London | oui | Système actuel depuis septembre 2001 (p. ex. LN26 ABC). |
| LO | prefix | letters | Borehamwood | London | oui | Système actuel depuis septembre 2001 (p. ex. LO26 ABC). |
| LP | prefix | letters | Borehamwood | London | oui | Système actuel depuis septembre 2001 (p. ex. LP26 ABC). |
| LR | prefix | letters | Borehamwood | London | oui | Système actuel depuis septembre 2001 (p. ex. LR26 ABC). |
| LS | prefix | letters | Borehamwood | London | oui | Système actuel depuis septembre 2001 (p. ex. LS26 ABC). |
| LT | prefix | letters | Borehamwood | London | oui | Système actuel depuis septembre 2001 (p. ex. LT26 ABC). |
| LU | prefix | letters | Sidcup | London | oui | Système actuel depuis septembre 2001 (p. ex. LU26 ABC). |
| LV | prefix | letters | Sidcup | London | oui | Système actuel depuis septembre 2001 (p. ex. LV26 ABC). |
| LW | prefix | letters | Sidcup | London | oui | Système actuel depuis septembre 2001 (p. ex. LW26 ABC). |
| LX | prefix | letters | Sidcup | London | oui | Système actuel depuis septembre 2001 (p. ex. LX26 ABC). |
| LY | prefix | letters | Sidcup | London | oui | Système actuel depuis septembre 2001 (p. ex. LY26 ABC). |
| MA | prefix | letters | Manchester | Manchester et Merseyside | oui | Système actuel depuis septembre 2001 (p. ex. MA26 ABC). |
| MB | prefix | letters | Manchester | Manchester et Merseyside | oui | Système actuel depuis septembre 2001 (p. ex. MB26 ABC). |
| MC | prefix | letters | Manchester | Manchester et Merseyside | oui | Système actuel depuis septembre 2001 (p. ex. MC26 ABC). |
| MD | prefix | letters | Manchester | Manchester et Merseyside | oui | Système actuel depuis septembre 2001 (p. ex. MD26 ABC). |
| ME | prefix | letters | Manchester | Manchester et Merseyside | oui | Système actuel depuis septembre 2001 (p. ex. ME26 ABC). |
| MF | prefix | letters | Manchester | Manchester et Merseyside | oui | Système actuel depuis septembre 2001 (p. ex. MF26 ABC). |
| MG | prefix | letters | Manchester | Manchester et Merseyside | oui | Système actuel depuis septembre 2001 (p. ex. MG26 ABC). |
| MH | prefix | letters | Manchester | Manchester et Merseyside | oui | Système actuel depuis septembre 2001 (p. ex. MH26 ABC). |
| MJ | prefix | letters | Manchester | Manchester et Merseyside | oui | Système actuel depuis septembre 2001 (p. ex. MJ26 ABC). |
| MK | prefix | letters | Manchester | Manchester et Merseyside | oui | Système actuel depuis septembre 2001 (p. ex. MK26 ABC). |
| ML | prefix | letters | Manchester | Manchester et Merseyside | oui | Système actuel depuis septembre 2001 (p. ex. ML26 ABC). |
| MM | prefix | letters | Manchester | Manchester et Merseyside | oui | Système actuel depuis septembre 2001 (p. ex. MM26 ABC). |
| MO | prefix | letters | Manchester | Manchester et Merseyside | oui | Système actuel depuis septembre 2001 (p. ex. MO26 ABC). Non attribué aux concessionnaires par la voie ordinaire, mais réservé à la vente spéciale de la DVLA (plaques personnalisées). |
| MP | prefix | letters | Manchester | Manchester et Merseyside | oui | Système actuel depuis septembre 2001 (p. ex. MP26 ABC). |
| MR | prefix | letters | Manchester | Manchester et Merseyside | oui | Système actuel depuis septembre 2001 (p. ex. MR26 ABC). Non attribué aux concessionnaires par la voie ordinaire, mais réservé à la vente spéciale de la DVLA (plaques personnalisées). |
| MS | prefix | letters | Manchester | Manchester et Merseyside | oui | Système actuel depuis septembre 2001 (p. ex. MS26 ABC). Non attribué aux concessionnaires par la voie ordinaire, mais réservé à la vente spéciale de la DVLA (plaques personnalisées). |
| MT | prefix | letters | Manchester | Manchester et Merseyside | oui | Système actuel depuis septembre 2001 (p. ex. MT26 ABC). |
| MU | prefix | letters | Manchester | Manchester et Merseyside | oui | Système actuel depuis septembre 2001 (p. ex. MU26 ABC). |
| MV | prefix | letters | Manchester | Manchester et Merseyside | oui | Système actuel depuis septembre 2001 (p. ex. MV26 ABC). |
| MW | prefix | letters | Manchester | Manchester et Merseyside | oui | Système actuel depuis septembre 2001 (p. ex. MW26 ABC). |
| MX | prefix | letters | Manchester | Manchester et Merseyside | oui | Système actuel depuis septembre 2001 (p. ex. MX26 ABC). |
| MY | prefix | letters | Manchester | Manchester et Merseyside | oui | Système actuel depuis septembre 2001 (p. ex. MY26 ABC). Non attribué aux concessionnaires par la voie ordinaire, mais réservé à la vente spéciale de la DVLA (plaques personnalisées). |
| NA | prefix | letters | Newcastle | Nord | oui | Système actuel depuis septembre 2001 (p. ex. NA26 ABC). |
| NB | prefix | letters | Newcastle | Nord | oui | Système actuel depuis septembre 2001 (p. ex. NB26 ABC). |
| NC | prefix | letters | Newcastle | Nord | oui | Système actuel depuis septembre 2001 (p. ex. NC26 ABC). |
| ND | prefix | letters | Newcastle | Nord | oui | Système actuel depuis septembre 2001 (p. ex. ND26 ABC). |
| NE | prefix | letters | Newcastle | Nord | oui | Système actuel depuis septembre 2001 (p. ex. NE26 ABC). |
| NG | prefix | letters | Newcastle | Nord | oui | Système actuel depuis septembre 2001 (p. ex. NG26 ABC). |
| NH | prefix | letters | Newcastle | Nord | oui | Système actuel depuis septembre 2001 (p. ex. NH26 ABC). |
| NJ | prefix | letters | Newcastle | Nord | oui | Système actuel depuis septembre 2001 (p. ex. NJ26 ABC). |
| NK | prefix | letters | Newcastle | Nord | oui | Système actuel depuis septembre 2001 (p. ex. NK26 ABC). |
| NL | prefix | letters | Newcastle | Nord | oui | Système actuel depuis septembre 2001 (p. ex. NL26 ABC). |
| NM | prefix | letters | Newcastle | Nord | oui | Système actuel depuis septembre 2001 (p. ex. NM26 ABC). |
| NN | prefix | letters | Newcastle | Nord | oui | Système actuel depuis septembre 2001 (p. ex. NN26 ABC). |
| NO | prefix | letters | Newcastle | Nord | oui | Système actuel depuis septembre 2001 (p. ex. NO26 ABC). |
| NP | prefix | letters | Stockton | Nord | oui | Système actuel depuis septembre 2001 (p. ex. NP26 ABC). |
| NR | prefix | letters | Stockton | Nord | oui | Système actuel depuis septembre 2001 (p. ex. NR26 ABC). |
| NS | prefix | letters | Stockton | Nord | oui | Système actuel depuis septembre 2001 (p. ex. NS26 ABC). |
| NT | prefix | letters | Stockton | Nord | oui | Système actuel depuis septembre 2001 (p. ex. NT26 ABC). |
| NU | prefix | letters | Stockton | Nord | oui | Système actuel depuis septembre 2001 (p. ex. NU26 ABC). |
| NV | prefix | letters | Stockton | Nord | oui | Système actuel depuis septembre 2001 (p. ex. NV26 ABC). |
| NW | prefix | letters | Stockton | Nord | oui | Système actuel depuis septembre 2001 (p. ex. NW26 ABC). |
| NX | prefix | letters | Stockton | Nord | oui | Système actuel depuis septembre 2001 (p. ex. NX26 ABC). |
| NY | prefix | letters | Stockton | Nord | oui | Système actuel depuis septembre 2001 (p. ex. NY26 ABC). |
| OA | prefix | letters | Oxford | Oxford | oui | Système actuel depuis septembre 2001 (p. ex. OA26 ABC). |
| OB | prefix | letters | Oxford | Oxford | oui | Système actuel depuis septembre 2001 (p. ex. OB26 ABC). |
| OC | prefix | letters | Oxford | Oxford | oui | Système actuel depuis septembre 2001 (p. ex. OC26 ABC). |
| OD | prefix | letters | Oxford | Oxford | oui | Système actuel depuis septembre 2001 (p. ex. OD26 ABC). |
| OE | prefix | letters | Oxford | Oxford | oui | Système actuel depuis septembre 2001 (p. ex. OE26 ABC). |
| OF | prefix | letters | Oxford | Oxford | oui | Système actuel depuis septembre 2001 (p. ex. OF26 ABC). |
| OG | prefix | letters | Oxford | Oxford | oui | Système actuel depuis septembre 2001 (p. ex. OG26 ABC). |
| OH | prefix | letters | Oxford | Oxford | oui | Système actuel depuis septembre 2001 (p. ex. OH26 ABC). |
| OJ | prefix | letters | Oxford | Oxford | oui | Système actuel depuis septembre 2001 (p. ex. OJ26 ABC). |
| OK | prefix | letters | Oxford | Oxford | oui | Système actuel depuis septembre 2001 (p. ex. OK26 ABC). Non attribué aux concessionnaires par la voie ordinaire, mais réservé à la vente spéciale de la DVLA (plaques personnalisées). |
| OL | prefix | letters | Oxford | Oxford | oui | Système actuel depuis septembre 2001 (p. ex. OL26 ABC). |
| OM | prefix | letters | Oxford | Oxford | oui | Système actuel depuis septembre 2001 (p. ex. OM26 ABC). |
| ON | prefix | letters | Oxford | Oxford | oui | Système actuel depuis septembre 2001 (p. ex. ON26 ABC). Non attribué aux concessionnaires par la voie ordinaire, mais réservé à la vente spéciale de la DVLA (plaques personnalisées). |
| OO | prefix | letters | Oxford | Oxford | oui | Système actuel depuis septembre 2001 (p. ex. OO26 ABC). |
| OP | prefix | letters | Oxford | Oxford | oui | Système actuel depuis septembre 2001 (p. ex. OP26 ABC). |
| OR | prefix | letters | Oxford | Oxford | oui | Système actuel depuis septembre 2001 (p. ex. OR26 ABC). Non attribué aux concessionnaires par la voie ordinaire, mais réservé à la vente spéciale de la DVLA (plaques personnalisées). |
| OS | prefix | letters | Oxford | Oxford | oui | Système actuel depuis septembre 2001 (p. ex. OS26 ABC). Non attribué aux concessionnaires par la voie ordinaire, mais réservé à la vente spéciale de la DVLA (plaques personnalisées). |
| OT | prefix | letters | Oxford | Oxford | oui | Système actuel depuis septembre 2001 (p. ex. OT26 ABC). |
| OU | prefix | letters | Oxford | Oxford | oui | Système actuel depuis septembre 2001 (p. ex. OU26 ABC). |
| OV | prefix | letters | Oxford | Oxford | oui | Système actuel depuis septembre 2001 (p. ex. OV26 ABC). |
| OW | prefix | letters | Oxford | Oxford | oui | Système actuel depuis septembre 2001 (p. ex. OW26 ABC). |
| OX | prefix | letters | Oxford | Oxford | oui | Système actuel depuis septembre 2001 (p. ex. OX26 ABC). |
| OY | prefix | letters | Oxford | Oxford | oui | Système actuel depuis septembre 2001 (p. ex. OY26 ABC). |
| PA | prefix | letters | Preston | Preston | oui | Système actuel depuis septembre 2001 (p. ex. PA26 ABC). |
| PB | prefix | letters | Preston | Preston | oui | Système actuel depuis septembre 2001 (p. ex. PB26 ABC). |
| PC | prefix | letters | Preston | Preston | oui | Système actuel depuis septembre 2001 (p. ex. PC26 ABC). |
| PD | prefix | letters | Preston | Preston | oui | Système actuel depuis septembre 2001 (p. ex. PD26 ABC). |
| PE | prefix | letters | Preston | Preston | oui | Système actuel depuis septembre 2001 (p. ex. PE26 ABC). |
| PF | prefix | letters | Preston | Preston | oui | Système actuel depuis septembre 2001 (p. ex. PF26 ABC). |
| PG | prefix | letters | Preston | Preston | oui | Système actuel depuis septembre 2001 (p. ex. PG26 ABC). |
| PH | prefix | letters | Preston | Preston | oui | Système actuel depuis septembre 2001 (p. ex. PH26 ABC). |
| PJ | prefix | letters | Preston | Preston | oui | Système actuel depuis septembre 2001 (p. ex. PJ26 ABC). |
| PK | prefix | letters | Preston | Preston | oui | Système actuel depuis septembre 2001 (p. ex. PK26 ABC). |
| PL | prefix | letters | Preston | Preston | oui | Système actuel depuis septembre 2001 (p. ex. PL26 ABC). |
| PM | prefix | letters | Preston | Preston | oui | Système actuel depuis septembre 2001 (p. ex. PM26 ABC). |
| PN | prefix | letters | Preston | Preston | oui | Système actuel depuis septembre 2001 (p. ex. PN26 ABC). |
| PO | prefix | letters | Preston | Preston | oui | Système actuel depuis septembre 2001 (p. ex. PO26 ABC). |
| PP | prefix | letters | Preston | Preston | oui | Système actuel depuis septembre 2001 (p. ex. PP26 ABC). |
| PR | prefix | letters | Preston | Preston | oui | Système actuel depuis septembre 2001 (p. ex. PR26 ABC). |
| PS | prefix | letters | Preston | Preston | oui | Système actuel depuis septembre 2001 (p. ex. PS26 ABC). |
| PT | prefix | letters | Preston | Preston | oui | Système actuel depuis septembre 2001 (p. ex. PT26 ABC). |
| PU | prefix | letters | Carlisle | Preston | oui | Système actuel depuis septembre 2001 (p. ex. PU26 ABC). |
| PV | prefix | letters | Carlisle | Preston | oui | Système actuel depuis septembre 2001 (p. ex. PV26 ABC). |
| PW | prefix | letters | Carlisle | Preston | oui | Système actuel depuis septembre 2001 (p. ex. PW26 ABC). |
| PX | prefix | letters | Carlisle | Preston | oui | Système actuel depuis septembre 2001 (p. ex. PX26 ABC). |
| PY | prefix | letters | Carlisle | Preston | oui | Système actuel depuis septembre 2001 (p. ex. PY26 ABC). |
| RA | prefix | letters | Reading (Theale) | Reading | oui | Système actuel depuis septembre 2001 (p. ex. RA26 ABC). |
| RB | prefix | letters | Reading (Theale) | Reading | oui | Système actuel depuis septembre 2001 (p. ex. RB26 ABC). |
| RC | prefix | letters | Reading (Theale) | Reading | oui | Système actuel depuis septembre 2001 (p. ex. RC26 ABC). |
| RD | prefix | letters | Reading (Theale) | Reading | oui | Système actuel depuis septembre 2001 (p. ex. RD26 ABC). |
| RE | prefix | letters | Reading (Theale) | Reading | oui | Système actuel depuis septembre 2001 (p. ex. RE26 ABC). |
| RF | prefix | letters | Reading (Theale) | Reading | oui | Système actuel depuis septembre 2001 (p. ex. RF26 ABC). |
| RG | prefix | letters | Reading (Theale) | Reading | oui | Système actuel depuis septembre 2001 (p. ex. RG26 ABC). |
| RH | prefix | letters | Reading (Theale) | Reading | oui | Système actuel depuis septembre 2001 (p. ex. RH26 ABC). |
| RJ | prefix | letters | Reading (Theale) | Reading | oui | Système actuel depuis septembre 2001 (p. ex. RJ26 ABC). |
| RK | prefix | letters | Reading (Theale) | Reading | oui | Système actuel depuis septembre 2001 (p. ex. RK26 ABC). |
| RL | prefix | letters | Reading (Theale) | Reading | oui | Système actuel depuis septembre 2001 (p. ex. RL26 ABC). |
| RM | prefix | letters | Reading (Theale) | Reading | oui | Système actuel depuis septembre 2001 (p. ex. RM26 ABC). |
| RN | prefix | letters | Reading (Theale) | Reading | oui | Système actuel depuis septembre 2001 (p. ex. RN26 ABC). |
| RO | prefix | letters | Reading (Theale) | Reading | oui | Système actuel depuis septembre 2001 (p. ex. RO26 ABC). |
| RP | prefix | letters | Reading (Theale) | Reading | oui | Système actuel depuis septembre 2001 (p. ex. RP26 ABC). |
| RR | prefix | letters | Reading (Theale) | Reading | oui | Système actuel depuis septembre 2001 (p. ex. RR26 ABC). |
| RS | prefix | letters | Reading (Theale) | Reading | oui | Système actuel depuis septembre 2001 (p. ex. RS26 ABC). |
| RT | prefix | letters | Reading (Theale) | Reading | oui | Système actuel depuis septembre 2001 (p. ex. RT26 ABC). |
| RU | prefix | letters | Reading (Theale) | Reading | oui | Système actuel depuis septembre 2001 (p. ex. RU26 ABC). Non attribué aux concessionnaires par la voie ordinaire, mais réservé à la vente spéciale de la DVLA (plaques personnalisées). |
| RV | prefix | letters | Reading (Theale) | Reading | oui | Système actuel depuis septembre 2001 (p. ex. RV26 ABC). |
| RW | prefix | letters | Reading (Theale) | Reading | oui | Système actuel depuis septembre 2001 (p. ex. RW26 ABC). |
| RX | prefix | letters | Reading (Theale) | Reading | oui | Système actuel depuis septembre 2001 (p. ex. RX26 ABC). |
| RY | prefix | letters | Reading (Theale) | Reading | oui | Système actuel depuis septembre 2001 (p. ex. RY26 ABC). |
| SA | prefix | letters | Glasgow | Écosse | oui | Système actuel depuis septembre 2001 (p. ex. SA26 ABC). |
| SB | prefix | letters | Glasgow | Écosse | oui | Système actuel depuis septembre 2001 (p. ex. SB26 ABC). |
| SC | prefix | letters | Glasgow | Écosse | oui | Système actuel depuis septembre 2001 (p. ex. SC26 ABC). |
| SD | prefix | letters | Glasgow | Écosse | oui | Système actuel depuis septembre 2001 (p. ex. SD26 ABC). |
| SE | prefix | letters | Glasgow | Écosse | oui | Système actuel depuis septembre 2001 (p. ex. SE26 ABC). |
| SF | prefix | letters | Glasgow | Écosse | oui | Système actuel depuis septembre 2001 (p. ex. SF26 ABC). |
| SG | prefix | letters | Glasgow | Écosse | oui | Système actuel depuis septembre 2001 (p. ex. SG26 ABC). |
| SH | prefix | letters | Glasgow | Écosse | oui | Système actuel depuis septembre 2001 (p. ex. SH26 ABC). |
| SJ | prefix | letters | Glasgow | Écosse | oui | Système actuel depuis septembre 2001 (p. ex. SJ26 ABC). |
| SK | prefix | letters | Edinburgh | Écosse | oui | Système actuel depuis septembre 2001 (p. ex. SK26 ABC). |
| SL | prefix | letters | Edinburgh | Écosse | oui | Système actuel depuis septembre 2001 (p. ex. SL26 ABC). |
| SM | prefix | letters | Edinburgh | Écosse | oui | Système actuel depuis septembre 2001 (p. ex. SM26 ABC). |
| SN | prefix | letters | Edinburgh | Écosse | oui | Système actuel depuis septembre 2001 (p. ex. SN26 ABC). |
| SO | prefix | letters | Edinburgh | Écosse | oui | Système actuel depuis septembre 2001 (p. ex. SO26 ABC). |
| SP | prefix | letters | Dundee | Écosse | oui | Système actuel depuis septembre 2001 (p. ex. SP26 ABC). |
| SR | prefix | letters | Dundee | Écosse | oui | Système actuel depuis septembre 2001 (p. ex. SR26 ABC). |
| SS | prefix | letters | Dundee | Écosse | oui | Système actuel depuis septembre 2001 (p. ex. SS26 ABC). |
| ST | prefix | letters | Dundee | Écosse | oui | Système actuel depuis septembre 2001 (p. ex. ST26 ABC). |
| SU | prefix | letters | Aberdeen | Écosse | oui | Système actuel depuis septembre 2001 (p. ex. SU26 ABC). Non attribué aux concessionnaires par la voie ordinaire, mais réservé à la vente spéciale de la DVLA (plaques personnalisées). |
| SV | prefix | letters | Aberdeen | Écosse | oui | Système actuel depuis septembre 2001 (p. ex. SV26 ABC). |
| SW | prefix | letters | Aberdeen | Écosse | oui | Système actuel depuis septembre 2001 (p. ex. SW26 ABC). |
| SX | prefix | letters | Inverness | Écosse | oui | Système actuel depuis septembre 2001 (p. ex. SX26 ABC). |
| SY | prefix | letters | Inverness | Écosse | oui | Système actuel depuis septembre 2001 (p. ex. SY26 ABC). |
| VA | prefix | letters | Worcester | Vallée de la Severn | oui | Système actuel depuis septembre 2001 (p. ex. VA26 ABC). |
| VB | prefix | letters | Worcester | Vallée de la Severn | oui | Système actuel depuis septembre 2001 (p. ex. VB26 ABC). |
| VC | prefix | letters | Worcester | Vallée de la Severn | oui | Système actuel depuis septembre 2001 (p. ex. VC26 ABC). |
| VD | prefix | letters | Worcester | Vallée de la Severn | oui | Système actuel depuis septembre 2001 (p. ex. VD26 ABC). Non attribué aux concessionnaires par la voie ordinaire, mais réservé à la vente spéciale de la DVLA (plaques personnalisées). |
| VE | prefix | letters | Worcester | Vallée de la Severn | oui | Système actuel depuis septembre 2001 (p. ex. VE26 ABC). |
| VF | prefix | letters | Worcester | Vallée de la Severn | oui | Système actuel depuis septembre 2001 (p. ex. VF26 ABC). |
| VG | prefix | letters | Worcester | Vallée de la Severn | oui | Système actuel depuis septembre 2001 (p. ex. VG26 ABC). |
| VH | prefix | letters | Worcester | Vallée de la Severn | oui | Système actuel depuis septembre 2001 (p. ex. VH26 ABC). |
| VJ | prefix | letters | Worcester | Vallée de la Severn | oui | Système actuel depuis septembre 2001 (p. ex. VJ26 ABC). |
| VK | prefix | letters | Worcester | Vallée de la Severn | oui | Système actuel depuis septembre 2001 (p. ex. VK26 ABC). |
| VL | prefix | letters | Worcester | Vallée de la Severn | oui | Système actuel depuis septembre 2001 (p. ex. VL26 ABC). |
| VM | prefix | letters | Worcester | Vallée de la Severn | oui | Système actuel depuis septembre 2001 (p. ex. VM26 ABC). |
| VN | prefix | letters | Worcester | Vallée de la Severn | oui | Système actuel depuis septembre 2001 (p. ex. VN26 ABC). |
| VO | prefix | letters | Worcester | Vallée de la Severn | oui | Système actuel depuis septembre 2001 (p. ex. VO26 ABC). |
| VP | prefix | letters | Worcester | Vallée de la Severn | oui | Système actuel depuis septembre 2001 (p. ex. VP26 ABC). |
| VR | prefix | letters | Worcester | Vallée de la Severn | oui | Système actuel depuis septembre 2001 (p. ex. VR26 ABC). |
| VS | prefix | letters | Worcester | Vallée de la Severn | oui | Système actuel depuis septembre 2001 (p. ex. VS26 ABC). |
| VT | prefix | letters | Worcester | Vallée de la Severn | oui | Système actuel depuis septembre 2001 (p. ex. VT26 ABC). |
| VU | prefix | letters | Worcester | Vallée de la Severn | oui | Système actuel depuis septembre 2001 (p. ex. VU26 ABC). |
| VV | prefix | letters | Worcester | Vallée de la Severn | oui | Système actuel depuis septembre 2001 (p. ex. VV26 ABC). |
| VW | prefix | letters | Worcester | Vallée de la Severn | oui | Système actuel depuis septembre 2001 (p. ex. VW26 ABC). Non attribué aux concessionnaires par la voie ordinaire, mais réservé à la vente spéciale de la DVLA (plaques personnalisées). |
| VX | prefix | letters | Worcester | Vallée de la Severn | oui | Système actuel depuis septembre 2001 (p. ex. VX26 ABC). |
| VY | prefix | letters | Worcester | Vallée de la Severn | oui | Système actuel depuis septembre 2001 (p. ex. VY26 ABC). |
| WA | prefix | letters | Exeter | Ouest de l'Angleterre | oui | Système actuel depuis septembre 2001 (p. ex. WA26 ABC). |
| WB | prefix | letters | Exeter | Ouest de l'Angleterre | oui | Système actuel depuis septembre 2001 (p. ex. WB26 ABC). |
| WC | prefix | letters | Exeter | Ouest de l'Angleterre | oui | Système actuel depuis septembre 2001 (p. ex. WC26 ABC). Non attribué aux concessionnaires par la voie ordinaire, mais réservé à la vente spéciale de la DVLA (plaques personnalisées). |
| WD | prefix | letters | Exeter | Ouest de l'Angleterre | oui | Système actuel depuis septembre 2001 (p. ex. WD26 ABC). |
| WE | prefix | letters | Exeter | Ouest de l'Angleterre | oui | Système actuel depuis septembre 2001 (p. ex. WE26 ABC). |
| WF | prefix | letters | Exeter | Ouest de l'Angleterre | oui | Système actuel depuis septembre 2001 (p. ex. WF26 ABC). |
| WG | prefix | letters | Exeter | Ouest de l'Angleterre | oui | Système actuel depuis septembre 2001 (p. ex. WG26 ABC). |
| WH | prefix | letters | Exeter | Ouest de l'Angleterre | oui | Système actuel depuis septembre 2001 (p. ex. WH26 ABC). |
| WJ | prefix | letters | Exeter | Ouest de l'Angleterre | oui | Système actuel depuis septembre 2001 (p. ex. WJ26 ABC). |
| WK | prefix | letters | Truro | Ouest de l'Angleterre | oui | Système actuel depuis septembre 2001 (p. ex. WK26 ABC). |
| WL | prefix | letters | Truro | Ouest de l'Angleterre | oui | Système actuel depuis septembre 2001 (p. ex. WL26 ABC). |
| WM | prefix | letters | Bristol | Ouest de l'Angleterre | oui | Système actuel depuis septembre 2001 (p. ex. WM26 ABC). |
| WN | prefix | letters | Bristol | Ouest de l'Angleterre | oui | Système actuel depuis septembre 2001 (p. ex. WN26 ABC). |
| WO | prefix | letters | Bristol | Ouest de l'Angleterre | oui | Système actuel depuis septembre 2001 (p. ex. WO26 ABC). |
| WP | prefix | letters | Bristol | Ouest de l'Angleterre | oui | Système actuel depuis septembre 2001 (p. ex. WP26 ABC). |
| WR | prefix | letters | Bristol | Ouest de l'Angleterre | oui | Système actuel depuis septembre 2001 (p. ex. WR26 ABC). |
| WS | prefix | letters | Bristol | Ouest de l'Angleterre | oui | Système actuel depuis septembre 2001 (p. ex. WS26 ABC). |
| WT | prefix | letters | Bristol | Ouest de l'Angleterre | oui | Système actuel depuis septembre 2001 (p. ex. WT26 ABC). |
| WU | prefix | letters | Bristol | Ouest de l'Angleterre | oui | Système actuel depuis septembre 2001 (p. ex. WU26 ABC). |
| WV | prefix | letters | Bristol | Ouest de l'Angleterre | oui | Système actuel depuis septembre 2001 (p. ex. WV26 ABC). |
| WW | prefix | letters | Bristol | Ouest de l'Angleterre | oui | Système actuel depuis septembre 2001 (p. ex. WW26 ABC). |
| WX | prefix | letters | Bristol | Ouest de l'Angleterre | oui | Système actuel depuis septembre 2001 (p. ex. WX26 ABC). |
| WY | prefix | letters | Bristol | Ouest de l'Angleterre | oui | Système actuel depuis septembre 2001 (p. ex. WY26 ABC). |
| YA | prefix | letters | Leeds | Yorkshire | oui | Système actuel depuis septembre 2001 (p. ex. YA26 ABC). |
| YB | prefix | letters | Leeds | Yorkshire | oui | Système actuel depuis septembre 2001 (p. ex. YB26 ABC). |
| YC | prefix | letters | Leeds | Yorkshire | oui | Système actuel depuis septembre 2001 (p. ex. YC26 ABC). |
| YD | prefix | letters | Leeds | Yorkshire | oui | Système actuel depuis septembre 2001 (p. ex. YD26 ABC). |
| YE | prefix | letters | Leeds | Yorkshire | oui | Système actuel depuis septembre 2001 (p. ex. YE26 ABC). |
| YF | prefix | letters | Leeds | Yorkshire | oui | Système actuel depuis septembre 2001 (p. ex. YF26 ABC). |
| YG | prefix | letters | Leeds | Yorkshire | oui | Système actuel depuis septembre 2001 (p. ex. YG26 ABC). |
| YH | prefix | letters | Leeds | Yorkshire | oui | Système actuel depuis septembre 2001 (p. ex. YH26 ABC). |
| YJ | prefix | letters | Leeds | Yorkshire | oui | Système actuel depuis septembre 2001 (p. ex. YJ26 ABC). |
| YK | prefix | letters | Leeds | Yorkshire | oui | Système actuel depuis septembre 2001 (p. ex. YK26 ABC). |
| YL | prefix | letters | Leeds | Yorkshire | oui | Système actuel depuis septembre 2001 (p. ex. YL26 ABC). Aujourd'hui Leeds selon INF104 ; affecté à Sheffield en 2001/02 et dans les éditions plus anciennes. |
| YM | prefix | letters | Sheffield | Yorkshire | oui | Système actuel depuis septembre 2001 (p. ex. YM26 ABC). |
| YN | prefix | letters | Sheffield | Yorkshire | oui | Système actuel depuis septembre 2001 (p. ex. YN26 ABC). |
| YO | prefix | letters | Sheffield | Yorkshire | oui | Système actuel depuis septembre 2001 (p. ex. YO26 ABC). |
| YP | prefix | letters | Sheffield | Yorkshire | oui | Système actuel depuis septembre 2001 (p. ex. YP26 ABC). |
| YR | prefix | letters | Sheffield | Yorkshire | oui | Système actuel depuis septembre 2001 (p. ex. YR26 ABC). |
| YS | prefix | letters | Sheffield | Yorkshire | oui | Système actuel depuis septembre 2001 (p. ex. YS26 ABC). |
| YT | prefix | letters | Sheffield | Yorkshire | oui | Système actuel depuis septembre 2001 (p. ex. YT26 ABC). |
| YV | prefix | letters | Sheffield | Yorkshire | oui | Système actuel depuis septembre 2001 (p. ex. YV26 ABC). Aujourd'hui Sheffield selon INF104 ; affecté à Beverley en 2001/02 et dans les éditions plus anciennes. |
| YU | prefix | letters | Beverley | Yorkshire | oui | Système actuel depuis septembre 2001 (p. ex. YU26 ABC). Aujourd'hui Beverley selon INF104 ; affecté à Sheffield dans les éditions plus anciennes. |
| YW | prefix | letters | Beverley | Yorkshire | oui | Système actuel depuis septembre 2001 (p. ex. YW26 ABC). |
| YX | prefix | letters | Beverley | Yorkshire | oui | Système actuel depuis septembre 2001 (p. ex. YX26 ABC). |
| YY | prefix | letters | Beverley | Yorkshire | oui | Système actuel depuis septembre 2001 (p. ex. YY26 ABC). |
| TF | prefix | letters | Glasgow | Écosse | non | Historique : uniquement pour la période d'attribution 07 (de mars à août 2007), en complément des codes en S. |
| TJ | prefix | letters | Glasgow | Écosse | non | Historique : uniquement pour la période d'attribution 07 (de mars à août 2007), en complément des codes en S. |
| TK | prefix | letters | Edinburgh | Écosse | non | Historique : uniquement pour la période d'attribution 07 (de mars à août 2007), en complément des codes en S. |
| TN | prefix | letters | Edinburgh | Écosse | non | Historique : uniquement pour la période d'attribution 07 (de mars à août 2007), en complément des codes en S. A remplacé SN07, jugé offensant. |
| AZ | embedded | letters | Belfast | Irlande du Nord | non | Irlande du Nord, format p. ex. AAZ 1234. En voie de retrait : série close (attribution 1928–1999), uniquement plaques existantes et transferts. |
| BZ | embedded | letters | County Down | Irlande du Nord | non | Irlande du Nord, format p. ex. ABZ 1234. En voie de retrait : série close (attribution 1930–2000), uniquement plaques existantes et transferts. |
| CZ | embedded | letters | Belfast | Irlande du Nord | non | Irlande du Nord, format p. ex. ACZ 1234. En voie de retrait : série close (attribution 1932–2004), uniquement plaques existantes et transferts. |
| DZ | embedded | letters | County Antrim | Irlande du Nord | non | Irlande du Nord, format p. ex. ADZ 1234. En voie de retrait : série close (attribution 1932–1998), uniquement plaques existantes et transferts. |
| EZ | embedded | letters | Belfast | Irlande du Nord | non | Irlande du Nord, format p. ex. AEZ 1234. En voie de retrait : série close (attribution 1935–2009), uniquement plaques existantes et transferts. |
| FZ | embedded | letters | Belfast | Irlande du Nord | non | Irlande du Nord, format p. ex. AFZ 1234. En voie de retrait : série close (attribution 1938–2015), uniquement plaques existantes et transferts. |
| GZ | embedded | letters | Belfast | Irlande du Nord | non | Irlande du Nord, format p. ex. AGZ 1234. En voie de retrait : série close (attribution 1942–2023), uniquement plaques existantes et transferts. |
| HZ | embedded | letters | County Tyrone | Irlande du Nord | non | Irlande du Nord, format p. ex. AHZ 1234. En voie de retrait : série close (attribution 1944–2021), uniquement plaques existantes et transferts. |
| IA | embedded | letters | County Antrim | Irlande du Nord | non | Irlande du Nord, format p. ex. AIA 1234. En voie de retrait : série close (attribution 1903–1985), uniquement plaques existantes et transferts. |
| IB | embedded | letters | County Armagh | Irlande du Nord | non | Irlande du Nord, format p. ex. AIB 1234. En voie de retrait : série close (attribution 1903–1996), uniquement plaques existantes et transferts. |
| IG | embedded | letters | County Fermanagh | Irlande du Nord | oui | Irlande du Nord, format p. ex. AIG 1234. Série actuellement attribuée. Succède à IL depuis décembre 2004. |
| IJ | embedded | letters | County Down | Irlande du Nord | non | Irlande du Nord, format p. ex. AIJ 1234. En voie de retrait : série close (attribution 1903–1987), uniquement plaques existantes et transferts. |
| IL | embedded | letters | County Fermanagh | Irlande du Nord | non | Irlande du Nord, format p. ex. AIL 1234. En voie de retrait : série close (attribution 1904–2004), uniquement plaques existantes et transferts. |
| IW | embedded | letters | County Londonderry | Irlande du Nord | non | Irlande du Nord, format p. ex. AIW 1234. En voie de retrait : série close (attribution 1903–2000), uniquement plaques existantes et transferts. |
| JI | embedded | letters | County Tyrone | Irlande du Nord | non | Irlande du Nord, format p. ex. AJI 1234. En voie de retrait : série close (attribution 1903–1999), uniquement plaques existantes et transferts. |
| JZ | embedded | letters | County Down | Irlande du Nord | non | Irlande du Nord, format p. ex. AJZ 1234. En voie de retrait : série close (attribution 1946–2016), uniquement plaques existantes et transferts. |
| KZ | embedded | letters | County Antrim | Irlande du Nord | non | Irlande du Nord, format p. ex. AKZ 1234. En voie de retrait : série close (attribution 1947–2010), uniquement plaques existantes et transferts. |
| LZ | embedded | letters | County Armagh | Irlande du Nord | non | Irlande du Nord, format p. ex. ALZ 1234. En voie de retrait : série close (attribution 1947–2010), uniquement plaques existantes et transferts. |
| MZ | embedded | letters | Belfast | Irlande du Nord | oui | Irlande du Nord, format p. ex. AMZ 1234. Série actuellement attribuée. |
| NZ | embedded | letters | County Londonderry | Irlande du Nord | non | Irlande du Nord, format p. ex. ANZ 1234. En voie de retrait : série close (attribution 1949–2020), uniquement plaques existantes et transferts. |
| OI | embedded | letters | Belfast | Irlande du Nord | non | Irlande du Nord, format p. ex. AOI 1234. En voie de retrait : série close (attribution 1904–1982), uniquement plaques existantes et transferts. |
| OZ | embedded | letters | Belfast | Irlande du Nord | non | Irlande du Nord, format p. ex. AOZ 1234. En voie de retrait : série close (attribution 1950–1966), uniquement plaques existantes et transferts. Selon Wikipédia, devrait être la prochaine série de Belfast. |
| PZ | embedded | letters | Belfast | Irlande du Nord | non | Irlande du Nord, format p. ex. APZ 1234. En voie de retrait : série close (attribution 1953–1967), uniquement plaques existantes et transferts. |
| RZ | embedded | letters | County Antrim | Irlande du Nord | oui | Irlande du Nord, format p. ex. ARZ 1234. Série actuellement attribuée. |
| SZ | embedded | letters | County Down | Irlande du Nord | oui | Irlande du Nord, format p. ex. ASZ 1234. Série actuellement attribuée. |
| TZ | embedded | letters | Belfast | Irlande du Nord | non | Irlande du Nord, format p. ex. ATZ 1234. En voie de retrait : série close (attribution 1954–1967), uniquement plaques existantes et transferts. La série spéciale LTZ est utilisée depuis 2013 pour des autobus londoniens construits en Irlande du Nord. Selon Wikipédia, réaffecté à County Down (Downpatrick) depuis 2025 ; non confirmé officiellement. |
| UI | embedded | letters | Derry / Londonderry | Irlande du Nord | non | Irlande du Nord, format p. ex. AUI 1234. En voie de retrait : série close (attribution 1904–2023), uniquement plaques existantes et transferts. |
| UZ | embedded | letters | Belfast | Irlande du Nord | non | Irlande du Nord, format p. ex. AUZ 1234. En voie de retrait : série close (attribution 1955–1968), uniquement plaques existantes et transferts. Selon Wikipédia, réaffecté à County Antrim (Ballymena) depuis 2025 ; non confirmé officiellement. |
| VI | embedded | letters | Derry / Londonderry | Irlande du Nord | oui | Irlande du Nord, format p. ex. AVI 1234. Série actuellement attribuée. Succède à UI depuis octobre 2023. |
| VZ | embedded | letters | County Tyrone | Irlande du Nord | oui | Irlande du Nord, format p. ex. AVZ 1234. Série actuellement attribuée. |
| WZ | embedded | letters | Belfast | Irlande du Nord | non | Irlande du Nord, format p. ex. AWZ 1234. En voie de retrait : série close (attribution 1957–1969), uniquement plaques existantes et transferts. Selon Wikipédia, réaffecté à County Armagh depuis 2025 ; non confirmé officiellement. |
| XI | embedded | letters | Belfast | Irlande du Nord | non | Irlande du Nord, format p. ex. AXI 1234. En voie de retrait : série close (attribution 1921–1993), uniquement plaques existantes et transferts. |
| XZ | embedded | letters | County Armagh | Irlande du Nord | oui | Irlande du Nord, format p. ex. AXZ 1234. Série actuellement attribuée. |
| YZ | embedded | letters | County Londonderry | Irlande du Nord | oui | Irlande du Nord, format p. ex. AYZ 1234. Série actuellement attribuée. |
