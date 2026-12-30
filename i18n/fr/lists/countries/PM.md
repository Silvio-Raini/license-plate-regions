# Saint-Pierre-et-Miquelon (PM)

- Continent: Amérique du Nord
- Entrées: 3 (1 actifs, 2 inactifs)
- Données: [`PM.json`](../../data/countries/PM.json)
- Notes: [`PM.md`](../../notes/PM.md)
- Sources: [`PM.md`](../../sources/PM.md)

## Informations complémentaires

# Saint-Pierre-et-Miquelon (PM)

3 entrées : 1 active (`SPM` comme préfixe), 2 historiques (`SPM` comme suffixe, `975`).

**Actuellement:** Système propre, pas le SIV français. Depuis le 7 décembre 2000 : `SPM` + 1-3 chiffres + lettre de série. Il n'existe pas de codes distincts pour les communes de Saint-Pierre et Miquelon-Langlade.

**Historique:** Jusqu'en 1952, uniquement les numéros de série sans indicatifs régionaux. Du 2 janvier 1952 à 2000, le numéro était `SPM`.

**975 :** Le code INSEE n'apparaît pas dans la série normale. Il est documenté dans la série administrative 1992-2008 et dans une série de garages. Le Wikipédia allemand écrit qu'un champ droit avec `975` peut être inséré. La Wikipédia anglaise montre une plaque nord-américain avec `975`. Une attribution cohérente de `975` pour les nouveaux enregistrements n'est donc pas prouvée ; l'entrée est donc définie sur `is_active: false`.

**Non enregistré:** `D` dans l'ancienne série administrative `D 1 SPM` (lettre fonctionnelle), `W` pour les garages, séries diplomatiques et d'autorité.

**Lacunes:** Il n'a pas été possible de préciser officiellement si les nouvelles plaques ont aujourd'hui régulièrement un champ droit avec `975`. La série `SPM … W` pour garages est uniquement formulée comme « serait réservée » dans Wikipédia français.

## Sources

# Sources PM

- https://en.wikipedia.org/wiki/Saint_Pierre_and_Miquelon
- https://en.wikipedia.org/wiki/Vehicle_registration_plates_of_France
- https://fr.wikipedia.org/wiki/Plaque_d%27immatriculation_de_l%27outre-mer_fran%C3%A7ais
- https://de.wikipedia.org/wiki/Kfz-Kennzeichen_(Frankreich)
- https://de.wikipedia.org/wiki/Systematik_der_Kfz-Kennzeichen_(Frankreich)
- https://francoplaque.fr/site_html/spm.html
- https://francoplaque.fr/site_html/f_dom_f.html
- https://francoplaque.fr/site_html/f_dom_e.html
- https://francoplaque.fr/site_html/f_rec1f.html
- https://www.inaxys.com/ressources/domtom.php
- https://www.insee.fr/fr/information/7929495

## Codes

| Code | Position | Type | Région | Région parente | Actif | Notes |
| --- | --- | --- | --- | --- | --- | --- |
| SPM | prefix | letters | Saint-Pierre-et-Miquelon | Saint-Pierre und Miquelon | oui | Depuis le 7 décembre 2000 : SPM, puis un à trois chiffres et une lettre de série (p. ex. SPM 1 A). Identifie l'ensemble de la collectivité territoriale, et non Saint-Pierre ou Miquelon-Langlade séparément. Écart par rapport au format français 000 A 975, parce que les habitants voulaient conserver SPM. |
| SPM | suffix | letters | Saint-Pierre-et-Miquelon | Saint-Pierre und Miquelon | non | Historique du 2 janvier 1952 à 2000 : un à quatre chiffres, suivis de SPM (p. ex. 9287 SPM). |
| 975 | embedded | numbers | Saint-Pierre-et-Miquelon | Saint-Pierre und Miquelon | non | Historique : code territorial dans des séries spéciales, pas dans la série SPM normale. Série administrative du 2 janvier 1992 au 31 décembre 2008 au format 975D-1001A. Série garage attestée avec le suffixe 975 (0409 W 975, observée en 2011). 975N-1265A photographiée à Saint-Pierre. |
