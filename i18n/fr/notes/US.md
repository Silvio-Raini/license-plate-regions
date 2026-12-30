# États-Unis (US)

Ces remarques réunissent les notes de recherche de la partie 1 et de la partie 2. Aucune nouvelle donnée factuelle n'a été ajoutée. Les jeux de données des deux parties figurent ensemble dans le fichier du pays. Comme indiqué dans la partie 2, Porto Rico et les îles Vierges des États-Unis figurent dans leurs propres fichiers, consacrés à `PR` et `VI`.

## Partie 1 : d'Alabama à Montana et District of Columbia

`country_code` vaut `US` partout. Sont enregistrés les marqueurs géographiques visibles : numéros de comté, lettres de comté, noms de comté, codes municipaux, lettres de troop et lettres attestées des bureaux d'attribution. Ne sont pas enregistrées les plaques gouvernementales, militaires et diplomatiques, ni les lettres indiquant le poids ou le mois.

Les noms de comté utilisés comme codes suivent l'orthographe officielle des listes de comtés. La typographie ou l'abréviation exacte figurant sur chaque plaque n'a pas été vérifiée comté par comté.

### Actuellement avec un marqueur géographique

- **Alabama :** numéro de comté 1–67 au début. 1 Jefferson, 2 Mobile, 3 Montgomery, 4–67 par ordre alphabétique. Depuis 1941, avec une interruption en 1976–1981.
- **Connecticut :** 140 codes municipaux sur les plaques municipales, pas sur les voitures particulières standard.
- **Florida :** nom du comté en bas, proposé en option à la place de Sunshine State ou In God We Trust. Non disponible pour Miami-Dade County. Nom historique Dade jusque vers 1994.
- **Georgia :** nom du comté en bas depuis 1971, avec In God We Trust en option.
- **Hawaii :** première lettre. H/Z Hawaiʻi, K Kauaʻi, M/L Maui, les autres lettres sauf I, O, Q Honolulu.
- **Idaho :** code de comté depuis 1945, p. ex. 1A Ada, 10B Butte, V Valley.
- **Indiana :** numéro de comté 01–92 dans le coin inférieur.
- **Iowa :** nom du comté en bas depuis 1979.
- **Kansas :** code de comté à deux lettres depuis 1951, aujourd'hui préimprimé.
- **Kentucky :** nom du comté depuis 1927, aujourd'hui sur un autocollant.
- **Michigan :** plaques de shérif avec numéro de comté alphabétique 1–83. Voitures particulières standard sans code de comté.
- **Mississippi :** nom du comté en bas et préfixe à deux lettres. La troisième lettre fait partie du numéro de série.
- **Montana :** numéro de comté 1–56 depuis 1934, inchangé. Plaques optionnelles sans code de comté.

### Sans marqueur de comté actuel sur les plaques standard

Alaska, Arizona, Arkansas, California, Colorado, Delaware, District of Columbia, Illinois, Louisiana, Maine, Maryland, Massachusetts, Minnesota, Missouri. Les codes historiques figurent dans le JSON lorsqu'une liste est attestée. Delaware, District of Columbia, Illinois, Maine, Maryland, Massachusetts, Minnesota et Missouri n'avaient pas de codes de comté dans les sources examinées. Alaska : aucun code de borough trouvé. District of Columbia affiche le nom de la juridiction, sans sous-régions.

### Historique, enregistré en complément

Arizona : codes de comté 1922–1944 et noms de comté 1936–1938 ; Arkansas 1957–1967 ; California : bureaux d'attribution 1929–1933 ; Colorado 1932–1999 ; Florida : numéros 1938–1977 ; Georgia : numéros 1957–1970 ; Hawaii 1940 et lettres plus anciennes de Honolulu ; Idaho 1934–1944 ; Indiana : lettres 1950–1962, numéros 1963–2008, débordement 93–99, nom du comté sur un autocollant vers 1987–1993 ; Iowa : codes 1922–1984 ; Kansas : numéros 1930–1950 ; troop de la Louisiana State Police 1964–1996 ; Michigan 1939–1969 ; Mississippi : numéros et lettres 1961–1973 ainsi que blocs de lettres à partir de 1976.

### Lacunes

- Alabama 1976–1981 : comté sur un autocollant, libellé non attesté.
- Arizona 1929 : blocs de numéros sans liste de codes ; 1930–31 : la lettre en haut à gauche est enregistrée ; 1945–1946 : codage par comté, mais sans liste ; 1947–1958 : uniquement allaboutlicenseplates.
- Arkansas : ShopLicensePlates et allaboutlicenseplates concordent sur l'attribution des numéros, mais pas sur l'année du changement (1961 et 1963 respectivement).
- California : 1921–1928 uniquement des blocs de numéros, non enregistrés comme codes. 1930 tiré de California Highways and Public Works. 1932–1933 uniquement allaboutlicenseplates. 1934–1940 et les bureaux ultérieurs ne sont couverts que de façon lacunaire et n'ont donc pas été inclus. allaboutlicenseplates écrit par ailleurs que California n'a jamais utilisé de codes de comté ; les lettres des bureaux ne sont pas des codes de comté.
- Colorado : le tableau de Wikipédia des blocs effectivement attribués ne contient ni I, ni O, ni Q. Il n'est pas indiqué séparément si certaines combinaisons avec I/O sont apparues à partir de juillet 1992.
- Iowa 1922–1927 : uniquement allaboutlicenseplates. La liste des comtés de Wikipédia affirme que le numéro alphabétique était déjà en vigueur en 1922–1978 ; le tableau des plaques la contredit pour les premières années. Les blocs de lettres d'Iowa 1985–1996 n'ont pas été inclus, car les listes de collectionneurs sont contradictoires.
- Michigan 1933–1939 : blocs de numéros sans attribution complète, à l'exception des codes alphabétiques de 1939. 1979–1982 : séries par comté, sans liste de codes. Wikipédia indique HJ-HH pour Macomb en 1942–1943 ; c'est la plage d'allabout qui a été retenue.
- Mississippi : attribution des lettres 1963–1968 uniquement d'après allaboutlicenseplates. Le tableau des blocs de Wikipédia est signalé comme incomplet ; la colonne 2018–aujourd'hui cite les 82 comtés.
- Kentucky : le marqueur visible est le nom du comté. Aucun numéro de comté imprimé n'est attesté.
- Louisiana avant 1964 : attribution par blocs selon les bureaux, aucun code visible attesté.
- La graphie exacte des noms de comté sur les plaques des États de Florida, Georgia, Iowa, Kentucky et Mississippi n'a pas été vérifiée au cas par cas.

## Partie 2 : de Nebraska à Wyoming

État des données : 30 décembre 2026. 26 043 entrées, dont 729 actives et 25 314 historiques.

Les États qui n'ont pas d'entrée propre dans le fichier JSON n'ont, sur les plaques standard, ni codes de comté actuels ni codes de comté attestés par le passé. C'est le cas de North Dakota, Oregon, Pennsylvania, Rhode Island, South Carolina, Utah, Vermont, Virginia, West Virginia et Wisconsin. West Virginia code le mois d'expiration, et non le comté. Wisconsin codait autrefois les classes de poids.

### Systèmes actuels

- **Nebraska :** numéro de comté avant le trait d'union dans 90 comtés. Douglas (1), Lancaster (2) et Sarpy (59) utilisent le format ABC 123 depuis 2002. Les mêmes numéros restent actifs sur les County Message Plates.
- **Wyoming :** numéro de comté 1–23 sur le bord gauche, toujours attribué. 99 est une plaque de voiture de location et n'est pas inclus.
- **South Dakota :** numéro de comté depuis 1987, selon le système de 1956. 66 numéros actifs. Washabaugh (66) a pris fin en 1983.
- **Ohio :** le nom du comté sur l'autocollant du bas est la règle. Le numéro 01–88 reste disponible sur demande et sur les plaques spéciales. Les deux formes sont actives.
- **Tennessee :** nom du comté sur l'autocollant du bas, actuel.
- **Texas :** nom du comté sur l'autocollant d'immatriculation, et non dans la série de la plaque. 254 comtés. Sur les voitures particulières, l'autocollant est apposé sur le pare-brise, sinon sur la plaque arrière.
- **New Jersey :** plaques standard sans code de comté depuis 1959. La première lettre des « courtesy plates » reste un code de comté.
- **North Carolina :** série spéciale OBX pour Dare County depuis 1999.

### Systèmes historiques

- Nebraska : codes alphabétiques en 1951, puis de nouveau des numéros. Plus tard, numéros de comté superposés : 5/9 pour Sarpy (de la base 1972–75 jusqu'en 2001) et 2/1 pour Scotts Bluff (1976–83 uniquement).
- Nevada 1954–1981, New Hampshire 1949–1979, Washington 1935–1981 : codes alphabétiques, plages développées en détail.
- New Jersey 1926–1938 : lettres seules ; 1939–1958 : blocs à deux lettres.
- New Mexico : numéros 1947–1974, puis nom du comté sur l'autocollant du haut jusqu'après 1996. Cibola n'a été créé qu'en 1981.
- New York : en 1922–1970, le comté était indiqué implicitement par les séries attribuées, avec de nombreuses exceptions. C'est l'attribution initiale de 1973 qui a été développée en détail.
- Oklahoma : numéros 1940–1962, deux lettres 1963–1982, trois lettres jusqu'en 2009, abréviation du comté sur l'autocollant du mois jusqu'en 2024. En 1939, des blocs de séries étaient attribués par comté et par antenne.
- Tennessee : numéros de comté 1939–1965 et 1971–1988 ; entre ces deux périodes, nom du comté sur l'autocollant.
- South Dakota : numéros 1925–1955, lettres 1976–1980, nom du comté sur l'autocollant du haut 1981–1986.

### Cas particuliers

- Dans les États d'Oklahoma, de Tennessee et de South Dakota, un même numéro peut désigner des comtés différents selon la période. Chaque période est indiquée dans `notes`.
- New Jersey 1939 : allaboutlicenseplates et la liste de Moini divergent sur plusieurs limites de blocs. Les deux attributions sont incluses et signalées dans `notes`.
- South Dakota : Wikipédia indique Shannon / Oglala Lakota. allaboutlicenseplates date le changement de nom de 2023 et cite les codes supplémentaires HG, LC et UO pour 1976–1980.
- Autocollants d'Oklahoma : selon Wikipédia, les abréviations de comté ont figuré sur l'autocollant à partir de 2010 ; elles ne sont plus délivrées depuis 2024. allaboutlicenseplates fait remonter les autocollants à 2011. `is_active` vaut false, car les abréviations ne sont plus attribuées.
- Tennessee : Wikipédia date les blocs de numéros plus récents de 1976–1983 et 1983–1988, allaboutlicenseplates de 1977–1983 et 1984–1988. Les numéros eux-mêmes concordent ; les années retenues sont celles de Wikipédia.
- New York : dans le tableau de Wikipédia, CTT figure à la fois pour Cattaraugus et pour St. Lawrence.

### Lacunes

- New York avant 1973 : aucune liste complète des séries par comté n'a été consultée. allaboutlicenseplates évoque d'innombrables exceptions et ne donne que des exemples d'attributions.
- Oklahoma 1981–2009 : les indications marquées d'un astérisque ou d'un double astérisque dans le tableau de Wikipédia (`AI*`, `Q**`, `I**`, `T**`) n'ont pas été développées en détail, car le tableau ne définit pas l'astérisque. Ont été développés en détail les codes à deux lettres, l'ajout d'une lettre supplémentaire signalé par « … » et les plages expressément indiquées.
- Oklahoma 1939 : Oklahoma County, Osage, Washington, Nowata et Rogers utilisaient des séries mixtes comportant des chiffres, et non des préfixes composés uniquement de deux lettres. Ces blocs ne sont pas inclus comme codes.
- New Mexico et South Dakota : l'inscription exacte du nom du comté sur l'autocollant (avec ou sans « County ») n'est attestée par aucune photo de plaque. C'est le nom du comté qui a été inclus.
- Virginia : la liste de codes de type consultée cite notamment CH pour Chesterfield County et CK pour Chesapeake City. Il s'agit d'une liste de plaques spéciales, et non d'un système complet par comté ; ces codes n'ont donc pas été repris comme codes de comté.
- Wisconsin : les plaques tribales, dont celle de Menominee, ne sont pas des codes de comté de la série standard. Aucune liste complète des tribus n'a été reprise.
- South Dakota : Armstrong County et Washington County n'avaient pas de numéros propres ; leurs plaques étaient délivrées depuis d'autres comtés. allaboutlicenseplates cite en outre les codes inexpliqués BB, MB, MF, MG, MK et MM.
- Ohio avant 1983 : les séries étaient attribuées par blocs selon les comtés ; aucune liste de blocs n'a été consultée.
