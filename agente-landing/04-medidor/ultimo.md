# Medición · lunes 21 de diciembre de 2026

Fuente: `weekly-2026-12-21.json` (generado hoy, sin errores) contra `weekly-2026-12-14.json`. Sitio 7 d, Gift, Masterclasses y Webpromo 14 d, Google 28 d (21-nov al 18-dic contra 24-oct al 20-nov). No hay pruebas "hero" ni "blog"; las vivas son gift, homegift y menu (B fijo).

## A/B vivos
- **Gift, botón del hero (desde 30-nov, 3 semanas).** Esta semana A 6.9% (5/72) vs B 21.3% (10/47), **+206%, p 0.02**. Acumulado: A 6.7% (18/268) vs B 15.3% (29/190), **+127%, p 0.003**. Por idioma esta semana: EN A 4/37 vs B 7/34, ES A 0/17 vs B 2/6, PT A 1/18 vs B 1/7.
- Muestra: la variante menor tiene 190 de 1,000 vistas, faltan ~810. La campaña bajó de 116 a 72 vistas por semana: no se llega. **No se declara ganadora por regla**, pero B no pierde en ningún idioma y la diferencia es sólida.
- Es clic a checkout, no venta. Gift 14 d: checkouts iniciados 9 (13), pagadas 8 (10). Sin tráfico para ver ventas por variante.
- **Instrucción al Implementador (solo con "dale 1" de Paola, aún sin dar):** fijar B en el hero de Gift y en la barra móvil: quitar el reparto y dejar la versión B en gift.html, es/gift.html y pt/gift.html. Cerrar la bitácora como "sin ganadora formal por muestra".
- **Franja de Gift en el home (homegift, desde 8-dic, 13 d).** A 2,726 vistas, B 2,616. Clics a la franja: **6 en B (0.23%)**, 0 en A (no tiene franja). EN 2, ES 4, PT 0. Llegadas a Gift por `utm_source=home-band`: 5. Compras atribuidas a la franja: 0 visibles. Supera 1,000 vistas y 7 días, pero **no se puede declarar ganadora**: la métrica de la prueba (CVR del home por variante) no existe, porque Hero Try Free y badges no llevan la variante (era la rec. 3 del 14-dic, sin "dale").
- **Instrucción al Implementador:** nada nuevo sin "dale". Opción sin riesgo para el 4-ene: quitar B (apagar la franja) si Paola no da "dale 3", porque 6 clics en 2,616 vistas no justifican ocupar el home y no hay forma de medir el costo.
- Menú móvil (B fijo): 238 vistas, 62 clics (**26.1%**; esperado 32%, antes 25.7%). Cerrado.
- Webpromo landing-kinedu (14 d): llegaron 437 (486, -10%), correos 95 (114, **-17%**), iniciaron 25 (26), pagadas **4 (6, -33%)**, ingreso **$314.50 ($477.30, -34%)**. De 437 que llegan, 4 pagan (0.9%). Un clic no es una venta. Sin `utm_source=blog` ni `home-band` en el JSON de Web Promos.

## Recomendaciones de la semana pasada
- Estratega 14-dic 1 (fijar B en Gift): **no se hizo**. Paola pidió explicación en el hilo, sin "dale". Los datos mejoraron (p 0.003).
- Estratega 14-dic 2 (PT atividades-bebe-3-meses): **no se hizo**, sin "dale". La página cayó a 46 clics (72), posición 4.4: el problema sigue.
- Estratega 14-dic 3 (variante en clics del home): **no se hizo**, sin "dale". Sigue sin guardrail.
- Investigador 17-dic (balbuciar PT, maternal ES, 2 años ES): **hechas hasta preview** el 18-dic, esperan "va". `es/blog/actividades-maternal` sigue perdiendo (38 clics menos en 28 d).
- Lecturas del 21-dic: PT atividades-criancas-1-ano **77 clics (80, -4%)**, PT atividades-sobre-animais **15 (63, -76%)**; el control atividades-maternal cae **70 (127, -45%)**. Sin efecto atribuible de las metas. Nodriza ES 26 (42). Calculadora ES 22 (55). El blog total bajó 20% (3,812 vs 4,760 clics): esto es tendencia del blog, no de cada cambio.

## Semana vs semana (cambios > 15% en negritas)
- Sitio: vistas **5,148 (9,420, -45%)**, únicos **1,702 (2,030, -16%)**, conversiones **199 (257, -23%)**, CVR 11.7% (12.7%). Sin Gift: 5,076 vistas y **3.68% por vista (2.52%, +46%)**: el CVR se recuperó. Hero Try Free **115 (162, -29%)**, App Store 82 (91), Google Play 55 (57). Contact us abierto 42 (49).
- Google 28 d: clics **5,771 (6,999, -18%)**, impresiones 1.10M (1.20M, -8%), posición **11.2 (9.3)**, CTR 0.52% (0.59%). Clics diarios: 1,162 esta semana contra 1,431 la anterior (-19%). Home -114 y /es -181. Bing 451 (564, **-20%**).
- Gift 14 d: vistas al checkout 852 (960, -11%), iniciados **9 (13, -31%)**, pagadas **8 (10, -20%)**.
- Masterclasses 14 d: visitors 818 (849), classViews 651 (660), checkoutsStarted **7 (12, -42%)**, purchases 2 (3), revenue **$61.52 ($99.73, -38%)**; 1 reembolso de $29.99.
- Assessment: completados 196 (193, +2%), compras 100 (100), cuentas 286 (277). Webpromo assessment-landing: llegaron 34 (35), correos 2 (4), pagadas 0.
- chatgpt.com mandó 69 vistas esta semana (114 al home EN la anterior).

## Alertas
- **Google bajó en todo**: clics -18%, posición 1.9 más abajo, home y /es pierden 295 clics. No hay cambio del sitio que lo explique; puede ser estacional (Navidad), sin confirmar. Que el Investigador revise home y /es en Search Console.
- Vistas -45% con únicos -16%: la semana pasada tenía más páginas por visita (4.6 contra 3.0). Causa sin confirmar; sin acción.
- Gift lleva 3 semanas sin tráfico suficiente: el "dale 1" ya, cada semana de espera deja a la mitad en la versión peor.
