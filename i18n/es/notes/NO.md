# Noruega (NO)

**Actual:** Dos letras indican la oficina de matriculación, seguida de cinco números.

**Regla para `is_active`:** `true` sólo para la actual serie de coches de cinco dígitos de cada oficina de registro (como de los avistamientos más altos en olavsplates, 29 de diciembre de 2026). Serie anterior, códigos de cuatro dígitos puros y placas de distribuidor, así como letras históricas están en `false`.

**Casos especiales:**
- Se aplican series eléctricas (EL familia) a nivel nacional; ES/EX/EY/EZ se registran como códigos de región anteriores con `false`. Según SNL, los automóviles eléctricos han podido recibir números de distrito de nuevo desde 2025.
- Las placas del concesionario se han emitido centralmente desde 2015, las placas de cuatro dígitos a nivel nacional desde 2017.
- Las placas provisionales no han tenido referencia regional desde 2013.
- 1913-1971: letras individuales (sólo coches antiguos).
- Svalbard (propietario del código ISO SJ) está listado bajo NO (ZN, FH, P).

**Gaps / deliberadamente excluidos:** CD, EL, FE (militar), GA, HY, JW (sólo en todo el país), placas de exportación con códigos de policía numéricos, placas de nombre de lugar 1900-1913.
