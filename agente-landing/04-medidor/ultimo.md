# Medición · lunes 30 de noviembre de 2026

Fuente: `weekly-2026-11-30.json` (hoy, sin errores). Límite: en history/ no están los JSON del 17 y 23-nov; "antes" sale de mi reporte del 23-nov (mismas ventanas: sitio 7 d, Masterclasses y Gift 14 d, Google 28 d).

## A/B
- **No hay ningún A/B vivo.** herobtn y herocopy cerrados el 18-nov, menú móvil B fijo desde el 24-nov. Instrucción al Implementador: ninguna.
- Cierre del menú (ventana 14 d, mezcla de antes y después del 24-nov): A 28.6% (16/56), B 31.2% (58/186), +9%, p 0.71. EN 27.3% vs 28.6%, ES 33% vs 34%, PT 33% vs 43% (muestras de 6 a 133). El +47% (p 0.06) de la semana pasada se encogió a +9%: B no fue ganadora clara, solo no perdió. Nunca llegó a 1,000 vistas.
- Residuos: herobtn muestra A 15.7% (28/178) vs B 6.6% (11/167), p 0.007, pero es ruido de visitantes con la variante guardada en localStorage tras el cierre (todos ven naranja). No es un resultado, no actuar. herocopy 10.7% vs 11.9%, p 0.72. blog: 0 beacons. hero layout: 1 vista.
- El reparto ya casi no manda beacons, aún quedan ~350 vistas con variante en 14 d. Sin acción.
- Webpromo landing-kinedu 7 d: llegaron 516 (560, -8%), correos 106 (119, -11%), iniciaron 22 (25), pagadas 4 (5), ingreso $272.18 ($389.24, **-30%**). Mix: 3 de p79-t7 ($225.90) y 1 de p49 ($46.28). El JSON no trae utm_source=blog. Un clic no es una venta: 8 de cada 10 que llegan no dejan correo y 4 pagan.

## Recomendaciones de la semana pasada
- Estratega 23-nov 1 (menú móvil B fijo): **se hizo** el 24-nov (dale 1 de Paola). Clics por apertura 31.2%, en línea con lo previsto (~32%).
- Estratega 23-nov 2 (publicar nodriza ES y cobertor PT): **se hizo** el 24-nov. Sin lectura aún: la ventana de Google termina el 27-nov. Lectura el 21-dic.
- Estratega 23-nov 3 (title y meta PT 1 año y animales): **se hizo** el 24-nov. animales 51 clics (65 en el corte previo) pos 6.5 (7.1): aún sin efecto, ventana casi toda anterior al cambio. Lectura 21-dic.
- Investigador 26-nov (dolor de pechos ES, brinquedos PET PT, lanugo PT): **no se hizo**, sin respuesta en este corrido. Sigue en el hilo.
- Extra: filtro de autorreferidos en track.js (25-nov) **hecho**. Home sin picos: el JSON ya no trae vistas del home de miles por día de bucle.
- Pendientes sin respuesta: `?lang=es|pt` (8 semanas), reescritura PT 1 año (suplida por la rec de metas), Masterclasses checkout ("espera" de Paola).

## Semana vs semana (marcado si pasa de 15%)
- **Sitio 7 d:** visitas 11,815 (9,373, **+26%**), únicos 5,881 (2,183, **+169%**), conversiones 409 (299, **+37%**), CVR **7.0%** (13.7%, **-49%**). Causa: tráfico de Gift. /pt/gift 2,851 vistas, /es/gift 1,492, /gift 325; Instagram 3,019 referidos (antes casi nada), m.facebook 820. Lectura: el CVR del hero no se rompió, se diluyó con visitas de una campaña que no usan el CTA del hero.
- **Google 28 d (24-oct al 27-nov):** clics 6,981 (6,999, plano), impresiones 1,204,217 (1,196,385, +1%), CTR 0.58%, posición 9.4 (9.3). La alza de +32% se estabilizó. Bing 573 clics (564, +2%).
- **Masterclasses 14 d:** visitors 404 (428, -6%), classViews 241 (297, **-19%**), checkoutsStarted 11 (20, **-45%**), purchases 0 (1), revenue $0 ($34.99). Fuentes: directo 358, email 97, push 34. Compradores históricos sin empezar clase: sigue en 0 (engagement: started 0 de 6 compradores).
- **Gift 14 d:** checkout_viewed 271 (13, ×21 desde el 27-nov: 94, 77, 47 y 40 por día), started 5 (3), created 5, **paid 3 (2, +50%)**, ingreso $169.97 ($119.98, +42%). Pagadas por idioma: ES 2 ($119.98), EN 1 ($49.99), PT 0. Conversión de la campaña: 3 de 271 vistas al checkout (1.1%). PT trae casi todas las visitas a /gift y 0 pagadas. Las visitas con utm_source=email o ig no vienen en el JSON (tabla Campañas (utm) de /analytics).
- **Assessment:** started 142 (132, +8%), completed 120 (111, +8%), compras 55 (55, plano), cuentas 204 (189). Webpromo assessment-landing: llegaron 32 (37, -14%), correos 2, pagadas 0.

## Para el Analista y el Estratega
- Gift es la noticia: tráfico ×20 hacia /gift por Instagram y Facebook, 3 pagadas. Medir por idioma y por utm (la tabla Campañas) y revisar por qué PT no paga. Para el CVR del sitio, separar /gift del resto.
- El hero y el menú ya no se mueven. Lo que queda es después del clic: 516 llegan a webpromo, 106 dan correo, 4 pagan.
- Masterclasses se enfrió (-19% clases vistas, -45% checkouts, 0 compras) tras subir la semana pasada.
- Google estable en 6,981 clics. Lecturas de lo publicado el 17, 21 y 24-nov: 15-dic y 21-dic.
