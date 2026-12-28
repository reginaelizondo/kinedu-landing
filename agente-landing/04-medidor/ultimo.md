# Medición · lunes 28 de diciembre de 2026

Fuente: `weekly-2026-12-28.json` (corrido hoy, sin errores) contra `weekly-2026-12-21.json`. Sitio 7 d, Gift, Masterclasses y Webpromo 14 d, Google 28 d (28-nov al 25-dic contra 31-oct al 27-nov). Los datos de la semana pasada se reexpresan un poco (vistas previas 5,438, no 5,148).

## A/B vivos
- No hay pruebas "hero" ni "blog". Solo hay datos de herobtn y herocopy con 1 vista: cerradas. Vivas: homegift. Gift y menú ya tienen B fijo.
- **Franja de Gift en el home (homegift, desde 8-dic, 20 d).** A 5,115 vistas, B 4,960. Clics a la franja: **7 en B (0.14%)**, 0 en A. EN 4, ES 3, PT 0 (PT tiene 2,003 vistas en B y cero clics). Hace 7 días eran 6 clics en 2,616 vistas: **1 clic nuevo en ~2,300 vistas**. Llegadas a Gift por `utm_source=home-band`: 3 esta semana. Sin compras atribuibles.
- Pasa 1,000 vistas por variante y 7 días, pero **no se puede declarar ganadora**: la métrica de la prueba (CVR del home por variante) no existe, porque Hero Try Free y los badges no llevan la variante (rec. 3 del 14-dic, sin "dale").
- **Instrucción al Implementador:** quitar B (apagar la franja homegift en index, es/index y pt/index, dejar la versión A) el 4-ene, salvo que Paola dé "dale" a medir por variante. 7 clics en 4,960 vistas no justifican ocupar el home. Un clic no es una venta: 0 ventas visibles.
- Gift hero (B fijo desde 21-dic, 0ea029c). Tras fijarse llegan 100 vistas a B y 17 clics al checkout (17.0%), A 32 vistas y 3 clics (9.4%) de antes del cambio. Cerrada sin ganadora formal por muestra. Lectura final el 4-ene: Gift 14 d, pagadas 7 (8), iniciados 8 (9).
- Menú móvil (B fijo): 1,552 vistas, 312 clics (**20.1%**): EN 26.1% (62/238), ES 20.9% (98/469), PT 18.0% (152/845). Antes 32% esperado. Cerrado; PT y ES, que son los que más entran, rinden menos que EN.

## Recomendaciones de la semana pasada
- Estratega 21-dic 1 (Gift B fijo): **se hizo** (21-dic, 0ea029c). Gift 20.0% por vista (17%).
- Estratega 21-dic 2 (PT atividades-bebe-3-meses): **se hizo** el 21-dic. 35 clics (66), pos 4.8. Ventana de Search Console aún sin cerrar, lectura 18-ene.
- Estratega 21-dic 3 (PT bebe-dorme-de-boca-aberta): **se hizo** el 21-dic. 56 clics (118), pos 3.7 (3.5). Pierde clics con posición estable: es CTR. Lectura 18-ene.
- Investigador 17-dic (balbuciar, maternal ES, 2 años ES): **publicadas** el 21-dic. `es/actividades-maternal` 20 clics (65). Lectura 18-ene.
- Investigador 24-dic (formas geométricas PT, carrinho PT, nodriza ES): **no se hizo**, sin "va". Nodriza ES 22 clics (38).
- Blog: clics **3,095 (4,671, -34%)**. Es tendencia del blog; sin efecto atribuible de ningún cambio.

## Semana vs semana (cambios > 15% en negritas)
- Sitio: vistas **11,741 (5,438, +116%)**, únicos **2,334 (1,764, +32%)**, conversiones **701 (217, +223%)**, CVR 30.0% (12.3%). Sin Gift: 11,651 vistas, **5.86% por vista (3.79%, +55%)**. Gift 90 vistas (83), 18 conversiones, 20.0% por vista.
- **Pico de marca el 22 y 23-dic:** Google dio 2,288 y 1,072 clics (normal: 110 a 210 al día). La consulta "kinedu" sube de 1,117 a **2,960** clics; /pt +1,765 y /es +742. Vistas /pt 4,320, / 3,896, /es 2,522. La causa no está en los datos (puede ser prensa, TV o redes); sin confirmar.
- CTAs: Hero Try Free **173 (115, +50%)**, Google Play **136 (55, +147%)**, App Store **122 (82, +49%)**, Contact us abierto **226 (42)**, enviado 64 (15). El salto de Contact us no tiene explicación; revisar que no sea ruido.
- Google 28 d: clics **8,102 (6,981, +16%)**, impresiones **1.03M (1.20M, -14%)**, posición **12.8 (9.4)**, CTR 0.78% (0.58%). Sin los 2 días del pico: ~4,740 clics, **-32%**. Bing 479 (573, **-16%**).
- Gift 14 d: vistas al checkout 796 (852), iniciados 8 (9), pagadas 7 (8), nuevos usuarios 7.
- Masterclasses 14 d: visitors 819 (818), classViews 617 (651), checkoutsStarted **2 (7, -71%)**, purchases **1 (2, -50%)**, revenue **$31.69 ($61.52, -48%)**. Afiliados: 8,524 clics, 4 ventas, $96.67.
- Assessment: completados 202 (196), compras 100 (100), cuentas **406 (286, +42%)**. Webpromo assessment-landing: llegaron 37, correos 1, pagadas 0.
- Webpromo landing-kinedu 14 d: llegaron **1,000 (437, +129%)**, correos 110 (95, +16%), iniciaron **32 (25, +28%)**, pagadas **7 (4, +75%)**, ingreso **$507.19 ($314.50, +61%)**. De 1,000 que llegan, 7 pagan (0.7%). Sin `utm_source=blog` en el JSON.

## Alertas
- El pico de marca duplicó vistas y conversiones del sitio pero **no las ventas**: masterclasses y Gift siguen planos o abajo. Leer las conversiones del sitio de esta semana con cuidado.
- Sin el pico, Google va **-32%** y la posición pasó de 9.4 a 12.8 (el 16-dic bajó de 11 a 16 y llegó a 24.5 el 24-dic). El Investigador debe revisar si hubo una actualización de Google; sin confirmar.
- Contact us abierto 226 (42): validar que no sea bot antes de leerlo como interés.
