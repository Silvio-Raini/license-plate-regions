# Noruega (NO)

**Actual:** Dos letras indican la oficina de matriculación, seguidas de cinco dígitos.

**Regla para `is_active`:** `true` solo para la serie en curso de cinco dígitos de cada oficina de matriculación para turismos (según los números más altos avistados en olavsplates, datos del 29 de diciembre de 2026). Las series anteriores, los códigos exclusivos de placas de cuatro dígitos y de placas de concesionario, así como las letras históricas, tienen el valor `false`.

**Casos especiales:**
- Las series para vehículos eléctricos (familia EL) se aplican a escala nacional; ES/EX/EY/EZ están registrados como antiguos códigos regionales con `false`. Según SNL, desde 2025 los coches eléctricos pueden volver a recibir números de distrito.
- Las placas de concesionario se asignan de forma centralizada desde 2015 y las placas de cuatro dígitos, a escala nacional desde 2017.
- Las placas provisionales no tienen vínculo regional desde 2013.
- 1913–1971: una sola letra (ahora solo vehículos clásicos).
- Svalbard (código ISO propio SJ) figura bajo NO (ZN, FH, P).

**Lagunas / elementos excluidos deliberadamente:** CD, EL, FE (ejército), GA, HY, JW (solo a escala nacional), placas de exportación con códigos policiales numéricos, placas con el nombre de la localidad 1900–1913.
