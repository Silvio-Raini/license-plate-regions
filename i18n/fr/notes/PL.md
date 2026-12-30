# Pologne (PL)

**Actuellement:** Les deux ou trois premiers caractères indiquent la voïvodie (1ère lettre) et le Powiat ou ville indépendante. La base juridique est l'annexe 13 du règlement Dz.U. 2024 pos. 1709 avec les changements 2025 poz. 939 et 2026 pos. 891. Les plaques d'immatriculation réduites portent uniquement la lettre de la voïvodie, les plaques d'immatriculation individuelles et temporaires portent la lettre plus un chiffre (0-9).

**Contenu :** Lettres de voïvodie, codes lettres-chiffres, tous les codes de powiat (380 powiats), STY, NOG, DB (expirés) et les codes du système 1976-2000 (`Polen` comme région mère).

**À propos de la règle pour `is_active` :** La lettre principale avec le premier code d'un comté ainsi que les autres codes pour lesquels wptr.pl produit une sortie sont actifs. Les codes restants attribués dans le règlement (notamment avec la deuxième lettre de voïvodie) sont en réserve chez `false`. C'est ma propre interprétation. LVB, ICZ, JNT, MGN, MKA et MOS sont actifs, créés sur wptr.pl, mais toujours sans carte enregistrée.

**Cas particuliers:**
- Des codes de différentes époques apparaissent deux fois (par exemple PL : Płock jusqu'en 2000, aujourd'hui Leszno).
- Varsovie possède de nombreux codes W ; les quartiers de la ville sont en `notes`.
- Le Wikipédia anglais nomme XD, VW, MO, YZ, IK, JR, AE pour les villes. wptr.pl n'affiche aucune sortie (apparemment liée à des plaques réduits), donc répertoriée en réserve.

**Lacunes:**
- Les systèmes antérieurs à 1976 (y compris 1956-1976, invalides depuis 1983) sont manquants.
- Les codes temporaires de 1976 (lettre + chiffre) sont manquants.
- Les combinaisons qui n'ont jamais été utilisées en 1976 (BS, CO, EB, GR, KF, KY, PE, TE, TW, SB, SF, SO, ZC, OR, WM, WV) sont omises.
- Les plaques d'immatriculation de service et d'autorité (H…) sont exclues comme précisé.
