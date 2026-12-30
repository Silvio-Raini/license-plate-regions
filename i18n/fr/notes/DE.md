# Allemagne (DE)

## Système

- Le code distinctif (1–3 lettres, pouvant comporter Ä, Ö, Ü) figure en tête et désigne le district d'immatriculation (arrondissement ou ville-arrondissement).
- Depuis le 1er novembre 2012, un district peut attribuer plusieurs codes (libéralisation des plaques d'immatriculation, « anciens codes d'immatriculation »). Un code peut aussi appartenir à plusieurs districts.

## État des données

769 codes : 714 actifs, 55 inactifs.

- Inactifs : 52 codes en voie de retrait selon le KBA, ainsi qu'OVP, UER et WBG (fixés selon le KBA, mais non attribués ; de ce fait, OVP et UER sont eux aussi en voie de retrait dans les faits).
- 28 codes actifs sont par ailleurs en voie de retrait dans un ancien arrondissement (par ex. AM, C, L, HZ). Cela est indiqué dans `notes`.

## Modélisation

- Un objet par code. Lorsque plusieurs districts sont concernés, ils figurent dans `region_name`, séparés par « / » ; pour BK, deux Länder figurent également dans `parent_region`.
- Les suppressions passées, dans certains anciens arrondissements, d'un code encore actif aujourd'hui (hormis celles mentionnées par le KBA) ne sont pas enregistrées.

## Cas particuliers

- SNH : de nouveau actif depuis le 1er octobre 2026 (encore en voie de retrait dans la liste du KBA du 16 avril 2026).
- VIB : ajout de l'arrondissement de Mühldorf a.Inn (attribution attestée depuis le 2 janvier 2019, absent de la liste du KBA).
- MU (arrondissement de Munich, depuis le 19 janvier 2026) et MUC (ville de Munich) sont de nouveaux codes.
- BU, SPR, NRÜ : retour annoncé pour 2027 dans la région de Hanovre ; encore `is_active: false`.

## Exclus

- Plaques fédérales, plaques des Länder, plaques de police, militaires et diplomatiques (BD, BP, BW, BWL, BYL, BBL, HEL, LSA, LSN, MVL, NL, NRW, RPL, SAL, SH, THL, THW, X, Y, 0).
- ROH (Rotenburg in Hannover) : toutes les plaques ont été échangées en 1995.
- Plaques antérieures à 1956 et plaques de la RDA.
- « AG » : entrée vide dans une liste de Wikipédia, sans attestation.

## Lacunes

- La liste la plus récente du KBA (état au 5 décembre 2026) n'a pas pu être consultée dans son intégralité. C'est le texte de l'édition du 16 avril 2026 qui a été utilisé ; seule la section A a été comparée à la version du 5 décembre 2026 (identique).
- Les données relatives à la réintroduction et à la suppression, ainsi que les mentions « Dérivé du nom », proviennent uniquement de Wikipédia.
