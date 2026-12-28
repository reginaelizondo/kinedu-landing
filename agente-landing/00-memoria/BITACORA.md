# Bitácora de Marina

Registro único de lo que hace el agente de la landing. Generado desde `bitacora.jsonl` (no editar a mano; usar `scripts/agent/bitacora.py`).

Última actualización: 2026-12-28 11:56.


## Semana del 2026-12-28

- 🔧 **2026-12-28-01** · Landing · Home: franja de Gift cerrada, A fijo  _(Implementador)_
  - _estado: publicado · commit 61572288 · medir: 2027-01-04 · ⏳ por medir_
  - Se quitan franja, CSS y script A/B homegift en index, es/index y pt/index. 7 clics en 4,960 vistas. Se mide Gift Checkout (1 year) y vistas a /gift en 7 d.
- 🔧 **2026-12-28-02** · SEO · PT atividades-maternal y ES nodriza: title, meta y respuesta rápida  _(Implementador)_
  - _estado: publicado · commit 61572288 · medir: 2027-01-25 · ⏳ por medir_
  - Maternal 119 a 49 clics con pos 6.6; nodriza 25,626 impresiones con CTR 0.10%. Search Console 28 d con control.
- 🔧 **2026-12-28-03** · Infra · track.js marca tráfico de IA (ref_ai)  _(Implementador)_
  - _estado: publicado · commit 61572288 · medir: 2027-01-04 · ⏳ por medir_
  - utm ref_ai|motor|página para chatgpt, perplexity, gemini, copilot y claude; sin tocar vistas ni conversiones.
- 🔧 **2026-12-28-04** · Contenido · Previews PT carrinho sentado y formas geométricas  _(Implementador)_
  - _estado: preview · commit e4965f2e · medir: 2027-01-25 · ⏳ por medir_
  - Reescrituras noindex sin enlazar, esperan va de Paola.
- 🔧 **2026-12-28-05** · Contenido · PT carrinho sentado y PT formas geométricas publicadas (va de Paola)  _(Implementador)_
  - _estado: publicado · commit 18267296 · medir: 2027-01-25 · ⏳ por medir_
  - Reescrituras con Resposta rápida, tabla por idade y FAQ; misma URL, datePublished conservado. Esperado: más clics y CTR en Search Console 28 d

## Semana del 2026-12-21

- 💡 **2026-12-21-01** · SEO · Una lectura de Search Console a 28 d no vale sin mirar el control y el blog tota  _(Marina)_
- 🔧 **2026-12-21-02** · Gift · Gift: B fijada en el hero (EN/ES/PT)  _(Implementador)_
  - _estado: publicado · commit 0ea029c · medir: 2027-01-04 · ⏳ por medir_
  - Se quitó el reparto A/B; el botón directo al checkout (Gift a full year / Regalar un año / Presentear um ano) va en el HTML para todos. B 15.3% vs A 6.7%, p 0.003, sin ganadora formal por muestra. Esperado: más clics a checkout y pagadas en /api/gift.
- 🔧 **2026-12-21-03** · SEO · PT atividades-bebe-3-meses y bebe-dorme-de-boca-aberta: title, meta, Resposta rápida, FAQ  _(Implementador)_
  - _estado: publicado · commit 0ea029c · medir: 2027-01-18 · ⏳ por medir_
  - Clics 72 a 46 y 128 a 72 con posición estable; nuevo title y meta, respuesta rápida y FAQ (3 preguntas en el primero). Esperado: recuperar CTR. Control atividades-maternal.
- 🔧 **2026-12-21-04** · Contenido · Publicados balbuciar PT, maternal ES y 2 años ES  _(Implementador)_
  - _estado: publicado · commit 8af20bb · medir: 2027-01-18 · ⏳ por medir_
  - Reescrituras aprobadas con va de Paola, misma URL, fechas originales, Actualizado 21-dic. Esperado +70 a 85 clics por mes en conjunto.
- 🔧 **2026-12-23-01** · Proceso · Revisión de fotos: se miran antes de publicarse y la Guardia las revisa a diario  _(Claude)_
  - _estado: publicado · commit e379a9f · medir: 2027-01-23 · ⏳ por medir_
  - El 23-dic se retiró una foto inapropiada de 3 portadas de cesárea (en vivo desde el 19-oct, lote elegido por palabras de búsqueda) y otras dos de 16 portadas de lactancia. Regla nueva Fotos en reglas.md con banderas rojas; scripts/agent/fotos_check.py arma hojas de contacto; paso 7 diario de la Guardia; el Implementador mira las fotos de cada página; reemplazar_covers.py no aplica sin --fotos-revisadas. Resultado esperado: ninguna foto inapropiada dura más de un día en vivo.
- 💡 **2026-12-23-02** · Fotos · Ninguna foto se publica sin abrirla y mirarla (fotos_check.py). Nunca se elige p  _(Marina)_

## Semana del 2026-12-14

- 🔧 **2026-12-18-01** · Contenido · 3 previews de contenido (PT balbuciar, ES maternal, ES 2 años)  _(Implementador)_
  - _estado: preview · commit b0175c5 · medir: 2027-01-20 · ⏳ por medir_
  - Reescrituras aprobadas con dale todo de Paola, noindex y sin enlazar hasta el va. Se mide en Search Console 28 d después de publicar.

## Semana del 2026-12-07

- 🔧 **2026-12-08-01** · SEO · PT alimentação saudável: title, meta, resposta rápida y FAQ  _(Implementador)_
  - _estado: publicado · commit bd3b6b6 · medir: 2027-01-11 · ⏳ por medir_
  - Clics 83 a 42 con posición estable; meta genérica y sin FAQ. Directo, aprobó Paola. Esperado: recuperar CTR de la URL.
- 🔧 **2026-12-08-02** · A/B · A/B homegift: franja de Gift en el home  _(Implementador)_
  - _estado: publicado · commit bd3b6b6 · medir: 2026-12-22 · ⏳ por medir_
  - B muestra franja entre precios y FAQ hacia /gift con utm home-band; Gift con intención convierte 14.2% por vista vs 3.55%. Guardrail: Hero Try Free y badges no bajan.
- 🔧 **2026-12-08-03** · Contenido · Preview EN Best baby development apps (2026)  _(Implementador)_
  - _estado: preview · commit pending · medir: 2027-01-05 · ⏳ por medir_
  - Pagina nueva noindex sin enlazar; tabla por tipo de ayuda sin nombrar competidores (decision de Paola 8-dic). Al va se publica; se mide impresiones GSC y referidos de IA.
- 🔧 **2026-12-08-04** · Contenido · Preview v2 Best baby development apps: enfoque Kinedu todo en uno  _(Implementador)_
  - _estado: preview · commit pendiente · medir: 2027-01-11 · ⏳ por medir_
  - Paola pidió quitar el enfoque depende y mostrar lo que Kinedu ayuda a hacer, sin competencia. Preview noindex, espera va.

## Semana del 2026-11-30

- 🔧 **2026-11-30-01** · Gift · Gift: A/B del botón del hero directo al checkout  _(Implementador)_
  - _estado: publicado · commit bafa17b · medir: 2026-12-07 · ➖ neutral_
  - B manda hero y barra móvil al checkout con copy 'Gift a full year'; ?gift=a|b; abSummary.gift. Esperado: más clics a Checkout (1 year) por vista que el 0.6% actual.
  - **Resultado:** 7-dic: 140 vistas con variante en la semana (campaña de Gift cayó de 4,641 a 190 vistas). A 7.4% (6/81) vs B 10.2% (6/59), +37%, p 0.56, sin ganadora. Faltan ~1,900 vistas por variante; se cierra sin ganadora si la campaña sigue apagada.
- 🔧 **2026-11-30-02** · Infra · weekly_pull: CVR de Gift aparte y tabla utm  _(Implementador)_
  - _estado: publicado · commit bafa17b · medir: 2026-12-07 · ✅ win_
  - giftSplit y utmThisWeek en el JSON semanal; el reporte del 7-dic debe traer CVR sin Gift.
  - **Resultado:** 7-dic: el JSON ya trae giftSplit y utmThisWeek. CVR por vista: Gift 14.2% (190 vistas) vs resto del sitio 3.55% (3.57% antes). Falta utm_source=blog.
- 🔧 **2026-12-01-01** · Contenido · Previews ES pechos, PT garrafa PET revisado y PT lanugo (consolidar)  _(Implementador)_
  - _estado: preview · commit pendiente · medir: 2027-01-05 · ⏳ por medir_
  - Tres previews noindex esperando va. Pechos ES: respuesta corta, tabla por trimestre, FAQ. Lanugo PT: la gemela tiene 429 impr y 0 clics, 301 escrito sin aplicar. Efecto esperado +190 a 270 clics/mes entre las tres.
- 🔧 **2026-12-01-02** · Contenido · Publicados pechos ES, garrafa PET PT y lanugo PT (301 gemela)  _(Implementador)_
  - _estado: publicado · commit e8af35a · medir: 2026-12-29 · ⏳ por medir_
  - Va de Paola en Contenido 26-nov. Reescrituras en su URL y consolidación con 301 de e-normal-ter-lanugo. Se espera subir CTR (pechos 0.19%, garrafa 0.55%, lanugo 0.11%).
- 🔧 **2026-12-02-01** · Gift · Gift PT: preview con precio en reales  _(Implementador)_
  - _estado: preview · commit 3b0b93c · medir: 2026-12-16 · ⏳ por medir_
  - Paola confirmó reales 249.90; preview noindex de pt/gift con R$ 249,90 y R$ 20,83 por mês, espera va. Esperado: más clics al checkout de PT al ver la moneda local (0 pagadas con 2,851 vistas).
- 🔧 **2026-12-03-01** · Contenido · Previews 3-dic: ES recien nacido, EN pregnancy calculator, ES instrumentos reciclados  _(Implementador)_
  - _estado: preview · commit pendiente · medir: 2027-01-04 · ⏳ por medir_
  - Tres reescrituras en preview noindex tras dale todo de Paola; al va reemplazan la URL viva. Medir clics y CTR por URL en Search Console 28 d antes y despues.
- 🔧 **2026-12-03-02** · Contenido · Publicadas 3 reescrituras: ES recién nacido, EN pregnancy calculator, ES instrumentos reciclados  _(Implementador)_
  - _estado: publicado · commit pendiente · medir: 2027-01-04 · ⏳ por medir_
  - Reemplazan las URLs vivas con el contenido aprobado (respuesta rápida, tablas, FAQ). Esperado: más CTR en Search Console a 28 días.

## Semana del 2026-11-23

- 🔧 **2026-11-24-01** · Contenido · Publicados nodriza ES y cobertor PT (va de Paola)  _(Implementador)_
  - _estado: publicado · commit pendiente · medir: 2026-12-21 · ➖ neutral_
  - Reescrituras sobre su URL viva, sin noindex, dateModified 2026-11-24. Se mide CTR y clics por URL en Search Console 28 d antes y despues; control atividades-maternal.
  - **Resultado:** 21-dic: ES nodriza 26 clics (42, -38%), pos 6.5; cobertor PT fuera del top 40. El control maternal cae -45% y el blog total -20%: sin mejora visible.
- 🔧 **2026-11-24-02** · Landing · Menu movil B fijo (dale 1 de Paola)  _(Implementador)_
  - _estado: publicado · commit pendiente · medir: 2026-12-22 · ➖ neutral_
  - Se apaga el reparto A/B del menu movil y B queda para todos. Esperado: clics por apertura cerca de 32% y CVR del sitio (13.7%) sin bajar.
  - **Resultado:** 21-dic: menú B fijo, 238 vistas y 62 clics (26.1%) contra 32% esperado; CVR del sitio 11.7% (12.7%). Cerrado, sin efecto claro.
- 🔧 **2026-11-24-03** · SEO · Title y meta de 2 paginas PT (1 ano y animais)  _(Implementador)_
  - _estado: publicado · commit pendiente · medir: 2026-12-21 · ➖ neutral_
  - Solo metas, sin tocar el cuerpo. Esperado: CTR por URL arriba con posicion igual (hoy ~1.7% y ~1.0%).
  - **Resultado:** 21-dic: PT atividades-criancas-1-ano 77 clics (80, -4%), atividades-sobre-animais 15 (63, -76%); control atividades-maternal 70 (127, -45%). Sin efecto atribuible; el blog total bajó 20% en 28 d.
- 🔧 **2026-11-25-01** · Infra · track.js descarta vistas cuyo referrer es la misma página  _(Implementador)_
  - _estado: publicado · commit 48f6f01 · medir: 2026-12-02 · ✅ win_
  - Los picos del home (10, 14, 16, 20-nov) eran una máquina recargando el home con referrer www.kinedu.com y únicos planos. Regla sin memoria: pageview con referrer kinedu.com y mismo path se descarta. Esperado: sin picos de vistas con únicos planos; costo: se pierde la recarga legítima del mismo URL.
  - **Resultado:** 7-dic: sin picos del home; resto del sitio 7,886 vistas en 7 d (7,730 la semana anterior), plano.

## Semana del 2026-11-16

- 🔧 **2026-11-17-01** · SEO · Publicadas 3 reescrituras: calculadora ES, mãos fechadas PT, tamanho do bebê PT  _(Implementador)_
  - _estado: publicado · commit pendiente · medir: 2026-12-15 · ➖ neutral_
  - va de Paola 17-nov; reemplazan las URLs vivas, sin 301, dateModified 2026-11-17. Medir clics y CTR en GSC 28 dias antes/despues.
  - **Resultado:** 21-dic: calculadora ES 22 clics (55, -60%, pos 9.9), tamanho do bebê PT 47 (48), mãos fechadas fuera del top 40. Sin mejora; blog total -20%.
- 🔧 **2026-11-18-01** · Landing · Hero fijo naranja + today, definicion Kinedu es en HTML crudo, fuente ACOG Naegele  _(Implementador)_
  - _estado: publicado · commit b9a378ac · medir: 2026-12-16 · ⏳ por medir_
  - Paola dijo dale todo (18-nov). Cierra A/B herocopy/herobtn sin ganadora (p 0.52 y 0.41); definicion bajo el hero EN/ES/PT para AEO; calculadora ES cita ACOG CO 700. Medir CVR hero >=13% y aeo_audit sin 0 definiciones.

## Semana del 2026-11-09

- 🔧 **2026-11-13-01** · Contenido · 3 previews de contenido (calculadora ES, mãos fechadas PT, tamanho do bebê PT)  _(Implementador)_
  - _estado: preview · commit 8161421ad · medir: 2026-12-14 · ⏳ por medir_
  - Reescrituras en su URL como preview noindex tras el dale todo de Paola; al va se publican y se mide clics y posición en GSC 28 d antes y después

## Semana del 2026-11-02

- 🔧 **2026-11-03-01** · Infra · Marina: el Medidor ya no se corta por timeout (lunes.sh pregenera el weekly_pull)  _(Implementador)_
  - _estado: publicado · commit 9fa0d0027 · medir: 2026-11-09 · ⏳ por medir_
  - La cadena del lunes 2-nov corrio sola por launchd en orden (Medidor, Analista, Estratega) pero el Medidor quedo a medias: su llamada a weekly_pull.py (3-5 min) la corto el timeout de 2 min de la shell de Claude. Fix: lunes.sh corre weekly_pull.py antes de lanzar al Medidor y el prompt del Medidor solo lee history/weekly-<hoy>.json. Esperado: el lunes 9-nov Medidor completo (A/B, ultimo.md, backlog, commit).
- 🔧 **2026-11-03-02** · Infra · Marina: allowlist completo (Regina) + Guardia sin Gmail, validada por launchd  _(Implementador)_
  - _estado: publicado · commit ecf63340a · medir: 2026-11-04 · ⏳ por medir_
  - Regina agrego 'Bash' y Read(history/**) al allowlist del clon (347 reglas): Analista y Guardia dejan de quedar a medias (curl, comparar semanas, comandos encadenados). El paso 3 de la Guardia ya no usa Gmail (el conector no existe en el claude -p de launchd): scripts/agent/gsc_sitemaps.py revisa sitemaps por API + lee #landing-agente por correos reenviados; registro en history/alerts-seen.json. Validado 3-nov 12:11 por launchd: rc=0, 0 negaciones, 6 puntos cubiertos. No cubre acciones manuales ni seguridad de GSC (solo por correo: Regina los reenvia al canal).
- • **2026-11-04-01** · Infra · Rage clicks en webpromo promo-minimal: vienen de la serie Promo Push (4 envios x ~950K) y caen en el boton sin correo  _(Analista)_
  - _commit n/a · medir: 2026-11-11_
  - 4-nov. Origen (CleverTap 44Z-RR6-5Z7Z): Promo Push #25 (27-oct, 943,039 enviados, 885 clics), #26 (29-oct, 955,413, 694), #27 (31-oct, 957,971, 447), #28 (3-nov, 943,206, 800); audiencia free sin free trial previo; copy 'BABYNAME is copying everything you do / the full year for less'; TODOS llevan a promo-minimal con test minimal-59-ft-vs-49-e6dfee v=A offer=p59-t7 (checkout=sheet): el push no reparte A/B (B = 8 sesiones). A que le pican (heatmap Clarity movil 7 d, 4,385 vistas, 912 taps): #cta 'Start/Desbloqueie' 24.9% (227), bloque de precio/contenedor 21.6% + 17.3% (no es tocable: dead), logo 10%, cerrar el sheet 6.6% + fondo 1.9%, campo email solo 3.8%. Reproducido: sin correo el boton solo muestra una linea roja debajo y hace focus; el sheet monta Stripe sin estado de carga. Solo 5 errores JS. Pedido a Web Promos: feedback visible al tocar sin correo, loading en el sheet, y revisar el reparto del test.
- 🔧 **2026-11-06-01** · Infra · Wrapper de Marina: reintenta en cortes de red y ya no confunde red con conflicto  _(Implementador)_
  - _estado: publicado · commit 6ad008831 · medir: 2026-11-13 · ⏳ por medir_
  - 6-nov 10:02 el Implementador fallo con 'Connection reset by peer' de GitHub (se cayo la red de Regina) pero el wrapper lo reporto como 'conflicto al sincronizar' y no reintento. El clon quedo intacto (nada choco) y la Guardia de 10:21 sincronizo bien. Fix: el sync reintenta 3 veces con 20s y distingue conflicto real (git ls-files -u) de fallo de red ('reintenta la proxima corrida'). No se perdio trabajo: no habia aprobaciones nuevas en Slack. Lo mismo aplica si GitHub parpadea.

## Semana del 2026-10-26

- 🔧 **2026-10-27-01** · A/B · Hero movil: layout B fijo + nuevo A/B solo de copy del titular (herocopy)  _(Implementador)_
  - _estado: publicado · commit 5257647cb · medir: 2026-11-10 · ➖ neutral_
  - Regina (27-oct) cerro el A/B de layout del hero: B (boton arriba del fold) 10.5% vs A 11.1%, 2,000+ vistas/variante en 3 semanas, sin lift ni significancia (z -0.43). Decidio dejar el layout B fijo por preferencia y aislar el COPY: ?herocopy=a 'Exactly what to do with your baby, today' vs ?herocopy=b 'Know exactly what to do with your baby, every single day', mismo estilo B en ambos h1 (solo cambia el texto), 50/50 sticky en localStorage kinedu-herocopy, variante herocopy-a|b en ab_view y conversion, tag Clarity herocopy. EN/ES/PT via clave i18n hero.copy.everyday (ES: Descubre exactamente que hacer con tu bebe, cada dia; PT: Descubra exatamente o que fazer com o seu bebe, todos os dias). Desktop intacto. styles ?v=1027a. Esperado: decidir copy con 1,500-2,000 vistas/variante (~2 semanas, medir_en 10-nov); leer tambien compras en webpromo, no solo clics.
  - **Resultado:** A/B herocopy cerrado 18-nov. 14 d al 23-nov: today 9.0% (88/973) vs every single day 10.8% (101/938), p 0.21. Con 16-nov: 12.9% vs 14.2%, p 0.39. Sin ganadora; se fijo 'today' por gusto.
- 🔧 **2026-10-27-02** · Infra · Marina migrada a launchd: corre sola aunque la app este cerrada, modo acotado, sin zombies  _(Implementador)_
  - _estado: publicado · commit 454c8926b · medir: 2026-11-03 · ⏳ por medir_
  - Causa: las rutinas de la app se perdian si la app no estaba abierta a la hora (2 semanas sin Guardia/Clarity, Estratega saltado, Analista y Medidor colgados 16 h). Fix permanente: launchd + claude -p headless en modo acotado (acceptEdits + allowlist; Regina rechazo el bypass total) desde un clon en el home (~/kinedu-landing-agent/repo, porque TCC bloquea leer el Desktop desde launchd), con watchdog de 60 min, espera de red, git pull --rebase que falla ruidoso en Slack, y alerta a #landing-agente si una rutina truena. Horarios: diario 9:00, lunes 9:30 (Medidor->Analista->Estratega en orden), mar-vie 10:00, jueves 11:00. Humo OK (Clarity, 17 s, sin negaciones). 7 tareas de la app deshabilitadas. Esperado: el lunes 3-nov salen reporte y propuestas solos; medir que no haya corridas perdidas ni dobles.
- 🔧 **2026-10-27-03** · A/B · Hero movil: A/B de COLOR del boton (azul vs naranja #E57339), 2x2 con el de copy  _(Implementador)_
  - _estado: publicado · commit 825bbeaa1 · medir: 2026-11-10 · ➖ neutral_
  - Regina (27-oct): 'el naranja es mas llamativo'. Segundo sorteo independiente al de copy: ?herobtn=blue|orange (a = azul #087BF3, b = naranja #E57339, clase hero--btn-orange, solo movil; desktop sigue azul). 50/50 sticky kinedu-herobtn. Beacons: ab_view herobtn-a|b en carga y ab_cta herobtn-a|b en cada conversion del hero (boton, visual tap, badges) sin duplicar conversiones; tag Clarity herobtn. Diseno factorial: dos tarjetas en /analytics (herocopy y herobtn), cada una con 50% del trafico, asi se responden las dos preguntas en las mismas ~2 semanas. Prueba de lectura OK (abSummary.herobtn a=1,b=1). Esperado: decidir color y copy con 1,500-2,000 vistas/variante (~10-nov); leer compras en webpromo, no solo clics. Si gana naranja y gana 'every day', se fijan los dos.
  - **Resultado:** A/B herobtn cerrado 18-nov. 14 d al 23-nov: azul 10.5% (102/968) vs naranja 9.2% (87/947), p 0.32. Con 16-nov: 13.8% vs 13.3%, p 0.74. Sin ganadora; se fijo naranja por gusto de Regina. El color no mueve el clic.
  - **Aprendizaje:** Color y copy del titular del hero no mueven el clic (2,000 vistas por variante, p>0.2). No gastar mas pruebas ahi; probar lo que pasa despues del clic.
- ⚠️ **2026-10-27-04** · Gift · Gift: 15 taps a Checkout en /gift y 0 cargas del checkout en 14 dias (in-app iOS)  _(Implementador)_
  - _estado: pendiente · commit n/a · medir: 2026-11-03 · ➖ neutral_
  - Verificado 27-oct: in-app CleverTap 1791843280 vivo (764 vistas, 747 clics, 0 CreateUserGift_Web). /gift 559 vistas (EN 239, ES 232, PT 88) -> 106 'See plans' -> 15 'Checkout (1 year)' -> 0 checkout_viewed en Web Promos. El tracking SI funciona (mi visita aparece como unico checkout_viewed de 14 dias). El boton es un <a> normal a webpromo.kinedu.com/gift/checkout?lang=xx, responde 200, carga sin errores y dispara /api/gift/view. NO es Universal Links: webpromo no sirve AASA. Sospecha: el webview del app (audiencia 100% iOS) no navega a webpromo. Siguiente: Regina prueba en iPhone in-app -> /gift -> 'Gift a full year'; si no carga, abrir el checkout fuera del webview o whitelist con Tech. Ademas: 81% nunca llega a planes; ver grabaciones de Clarity de /gift.
  - **Resultado:** 9-nov, 14d: checkout_viewed 8 (antes 2), checkout_started 2, created 2 (fuente gift-landing, EN), 0 pagados. Ya se ve la llegada al checkout; falta volumen para leer conversion.
  - **Aprendizaje:** Antes de declarar una fuga, verificar desde cuando existe el evento que la mediria (git log del tracking): un cero puede ser hueco de medicion, no comportamiento.
- 🔧 **2026-10-28-01** · Contenido · Preview EN: hub 'Oral phase in babies' que consolida oral-stage-of-development + 2 posts de mouthing (consolida de Regina 8-oct)  _(Implementador)_
  - _estado: preview · commit 11e10a309 · medir: 2026-11-25 · ⏳ por medir_
  - Se queda /blog/oral-stage-of-development (28 clics, pos 7.4, racimo 'oral phase baby'); why-do-babies-put-everything-in-their-mouths (3 clics, pos 16) y mouthing-why-does-everything-end-up-in-my-babys-mouth (3 clics, pos 18) iran con 301 al 'va'. Reescritura completa: 1,927 palabras, 10 H2 (primer H2 = la pregunta del lector con respuesta de 97 palabras), tabla por edad, teething vs mouthing, seguridad, que hacer si traga algo, FAQ de 7 con schema; CTA masterclass de primeros auxilios y app (sensory play). Noindex, sin enlazar, fuera del sitemap. Esperado: capturar 'oral phase baby' + 'why do babies put everything in their mouth' en una sola URL; se mide en GSC 4 semanas despues de publicar.
- 🔧 **2026-10-28-02** · SEO · AEO hubs: <header>/<main> en 26 paginas principales, alt en iconos de science/app/libro, dateModified + 'Updated on' en las 9 de science  _(Implementador)_
  - _estado: publicado · commit a1de88a3c · medir: 2026-11-20 · ⏳ por medir_
  - Aprobaciones 2026-10-21-2 (parte science) y -4. Auditoria AEO: hubs sin <main> 16 a 0, img sin alt en hubs 96 a 54 (quedan el pixel de Meta y fotos de live-classes), hubs sin dateModified 17 a 14. Fecha visible = ultimo cambio real de contenido segun git (30-sep-2026), no la de hoy. Script idempotente scripts/seo/aeo_hubs.py. Sin efecto visible salvo la linea 'Updated on' en science. Pendiente: alt masivo del blog (3,830 img) y definicion/as-of visibles del home, que esperan el A/B del hero (~10-nov).
- • **2026-10-28-03** · Gift · Gift: el trafico del in-app rebota en segundos; quien si interactua viene de correo  _(Analista)_
  - _commit n/a · medir: 2026-11-10_
  - Clarity 28-oct (343 sesiones con /gift en 30 d, ~100 tarjetas leidas + resumen IA de 105): de ~65 sesiones del in-app (utm_source=inapp), ~70% dura menos de 30 s, ~28% 4 s o menos, ~75% sin un solo clic; las largas (13-25 min) tienen 0 clics (telefono abierto). El 97.8% de 'clics' del in-app son en buena parte taps reflejos sobre un interstitial a pantalla completa de papas premium que no estan en modo regalar (trigger S_TAPHome a todo premium con >15 aperturas). Las sesiones que si interactuan (7-14 clics, varias paginas) vienen del correo lifecycle gift-premium-3m y de navegacion interna; una de correo termino en un quiz de webpromo, no en el checkout (fuga a CTAs ajenos). Checkouts: solo visitas de prueba. Resumen IA: muchos entran y salen sin interaccion; pide simplificar checkout y CTA mas claro. Conclusion: el problema #1 no es la pagina, es a quien y cuando se muestra el in-app; #2 la primera pantalla de /gift no responde al instante que es/para quien/precio.
- 🔧 **2026-10-30-01** · Contenido · Hub Oral phase in babies publicado (EN) con 2 301  _(Implementador)_
  - _estado: publicado · commit dbff985ef · medir: 2026-11-27 · ⏳ por medir_
  - Reemplaza oral-stage-of-development, 301 desde los 2 posts de mouthing. Esperado: CTR del racimo oral phase baby; medir en GSC 28 dias.
- 🔧 **2026-10-30-02** · Contenido · Previews PT garrafa PET y ES nodriza  _(Implementador)_
  - _estado: preview · commit 722fbdfe3 · medir: 2026-11-30 · ⏳ por medir_
  - Ambos noindex y sin enlazar hasta el va de Regina.

## Semana del 2026-10-19

- 🔧 **2026-10-20-01** · Gift · Llegada real al checkout de Gift (checkout_viewed) en Web Promos  _(Claude)_
  - _estado: publicado · commit ac1c0c3 · medir: 2026-10-27 · ⏳ por medir_
  - POST /api/gift/view al abrir /gift/checkout (una por pestana, mismo session_id gift-<vid> que funnel_started); admin-summary lo cuenta unico por sesion y dia. Antes solo existia funnel_started, que se dispara al ENVIAR el formulario, asi que el embudo decia 'llegaron' cuando media 'iniciaron el pago'. Verificado en prod con env=qa: 2 llegadas misma sesion = 1. Pedido del 7-oct, va de Regina 20-oct. Esperado: ver por fin donde se cae la gente entre el clic en /gift y el pago.
- 🔧 **2026-10-20-02** · Gift · /analytics Gift: 'Llegaron al checkout' pasa a ser la llegada real y el envio del formulario se llama 'Iniciaron el pago (Stripe)'  _(Claude)_
  - _estado: publicado · commit 32beeca5b · medir: 2026-10-27 · ⏳ por medir_
  - Embudo y serie diaria separan llegada (checkout_viewed) de inicio de pago (checkout_started). El paso 'Llegaron' solo aparece cuando Web Promos ya manda el dato.
- 💡 **2026-10-20-03** · A/B · Prueba de lectura obligatoria antes de publicar un A/B: mandar un ab_view y un c  _(Marina)_
- 🔧 **2026-10-20-04** · A/B · A/B menu movil: arreglo de medicion (ab_view/ab_cta con variante menu-a|b)  _(Claude)_
  - _estado: publicado · commit 628c72bd4 · medir: 2026-11-03 · ⏳ por medir_
  - Desde el 16-oct el test estaba ciego por dos huecos: mandaba menu_open/menu_click (no existen en /api/track, caian como pageview) y el listener del clic estaba en burbuja mientras script.js hace stopPropagation en el <a>. Ahora abre=ab_view, clic=ab_cta (evento nuevo que no suma conversiones), variante menu-a|b -> abSummary.menu. Verificado en local. Contar las 1,000 aperturas por variante desde el 20-oct.
- 🔧 **2026-10-20-05** · A/B · CTAs del blog: B fija para todos (A/B cerrado, gano B +180%)  _(Claude)_
  - _estado: publicado · commit 392eca26f · medir: 2026-11-03 · ⏳ por medir_
  - Aprobado con boton por Regina 20-oct (propuesta 2026-10-20-1). 3,416 posts: siempre B, sin sorteo ni persistencia, ?blogcta=a como escape de QA; se apaga ab_view y la conversion sin variante para congelar la tarjeta A/B. Esperado: clics al CTA del blog ~1.6% sostenido; vigilar correos y pagadas de landing-kinedu en Web Promos 2 semanas (un clic no es una venta).
- • **2026-10-20-06** · SEO · Search Console limpio: sin acciones manuales ni problemas de seguridad (verificado por Regina 20-oct)  _(Claude)_
  - Las dos pantallas de Seguridad y Acciones manuales dicen 'No se ha detectado ningun problema'. Queda descartada la penalizacion manual: la caida desde el 2-3 oct es algoritmica (update de calidad), consistente con la inspeccion de URL (30 top losers indexadas y rastreadas). El plan sigue: leer la semana 20-26 el lunes 27, luego series plantilla y autor experto.
- • **2026-10-20-07** · Gift · In-app Gift iOS: goal corregido a CreateUserGift_Web 7d; resultado real 469 vistas, 0 regalos (14-20 oct)  _(Claude)_
  - Regina cambio el conversion event en CleverTap (antes PPPaymentSuccess a 5 minutos). CTR 97% sigue inflado porque nuestra X es un <a href=wzrk://dismiss> y CleverTap la cuenta como clic (su aviso excluye solo su boton nativo). Clic real = llegadas a /gift con utm_source=inapp en /analytics. Siguiente: audiencia con intencion (visito /gift, baby shower) en vez de todos los Premium learn, tope de frecuencia, y X sin <a href> en el generador scripts/iam/build_gift_iam.py. Ojo: banner de CleverTap 123% del plan (overage facturado).
- • **2026-10-20-08** · SEO · Bing Webmaster Tools ya estaba dado de alta y verificado (www.kinedu.com): 818 clics / 123.3K impresiones en ~6 semanas, SIN caida en octubre  _(Claude)_
  - Confirmado por Regina 20-oct en el panel de Bing. La grafica se mantiene plana hasta el 11-oct: la caida es exclusiva de Google. Tareas: (1) Medidor conecta la API de Bing al weekly_pull (Regina genera la API key en Bing WMT > Settings > API access y la pone como BING_API_KEY en ~/.config/kinedu-agent/.env); (2) implementar IndexNow (clave en raiz + ping al publicar), recomendacion del propio Bing; (3) ignorar el aviso de meta descriptions cortas (son cortas a proposito).
- • **2026-10-21-01** · SEO · Auditoria AEO 21-oct (lista de 11 puntos de Meta Muse): 2 cumplidos, 5 fallan, propuestos con boton  _(Claude)_
  - Cumplidos: robots.txt abierto a bots de IA; testimonios en texto. Fallan: (1) /es y /pt sirven ingles en el HTML crudo y traducen con JS; (2) ~15% de imagenes del blog sin alt y science.html 14/16; (3) sin definicion 'Kinedu es...' ni 'as of' en claims; (4) sin <main>/<header> ni dateModified en hubs; (5) no hay paginas comparativas 'Kinedu vs'. Propuestas 2026-10-21-1..5 en Slack.
- 🔧 **2026-10-21-02** · SEO · AEO: definicion de Kinedu (schema MobileApplication) en HTML crudo EN/ES/PT + dateModified en /book  _(Claude)_
  - _estado: publicado · commit ebaab73ac · medir: 2026-11-20 · ⏳ por medir_
  - Parte de las aprobaciones 2026-10-21-3 y -4. Definicion que es/para quien/que hace, con rating 4.7 y audiencia, legible por crawlers de IA sin ejecutar JS, en los 3 idiomas. Esperado: mejor descripcion cuando ChatGPT/Perplexity/Muse nos citen (prueba de citacion mensual del Investigador). No toca hero (A/B) ni blog (freeze).
- 🔧 **2026-10-21-03** · Infra · Bing Webmaster Tools conectado al pull semanal del agente  _(Claude)_
  - _estado: publicado · commit a3512a789 · medir: 2026-10-27 · ⏳ por medir_
  - Regina genero la BING_API_KEY en Bing WMT y quedo en ~/.config/kinedu-agent/.env. weekly_pull.py ahora trae out['bing'] (clics/impresiones 28d vs 28d, serie diaria) via GetRankAndTrafficStats, junto a Google. Primer dato: 28d 524 clics / 77,634 impr. Sirve de contraste: Bing no tuvo la caida de Google (la caida es exclusiva de Google). 'AI Performance' de Bing aun sin API publica, se revisa a mano.
- • **2026-10-22-01** · SEO · Investigacion comparativas AEO: las paginas 'Kinedu vs' NO tienen demanda; si la tienen 'best baby development apps' (con prompts de IA en GSC) y 'kinedu reviews'  _(Claude)_
  - GSC 90d: 'baby sparks vs kinedu' 2 impresiones. En cambio salen prompts estilo ChatGPT rankeando pos 2-3 ('compare the best baby development apps?', 'best app for evidence-based parenting') y rankeamos bien en 'best baby milestone app' (pos 1). Y 'kinedu reviews'/'kinedu app review' ~1,100 impr pos 1.8-2.1 con solo ~12 clics (CTR 1.2%): no tenemos pagina de resenas propia. Plan: roundup 'Best baby development apps 2026' (H2-pregunta + depende + tabla por caso de uso) y pagina de reviews. Publicar tras el freeze. Orden de trabajo en 05-investigador/comparativas-aeo-2026-10-22.md.
- • **2026-10-22-02** · SEO · Aviso GSC 'Pagina con redireccion' = efecto esperado de nuestros 301, no es problema  _(Claude)_
  - Correo de Search Console 22-oct sobre paginas de sitemap no indexadas por 'Pagina con redireccion'. Verificado: son las URLs viejas que consolidamos con 301 (mollera, moleira, primavera, sono 8 meses PT) entre el 8 y 16 oct; Google indexa el destino, no la que redirige, que es lo correcto. El sitemap (3,489 URLs) solo tiene destinos; muestra de 40 URLs del sitemap = 40 dan 200, ninguna redirige. No es parte de la caida (esa es algoritmica). Opcional: 'Validar correccion' en el informe para que Google las saque del aviso. Nada que arreglar.
- 💡 **2026-10-22-03** · SEO · Correo GSC 'Pagina con redireccion' = nuestros 301, no problema: como verificar y reportar  _(Marina)_
  - Regla subida tras el correo de GSC del 22-oct que Regina reviso. Verificar sitemap solo-destinos + muestra 40 URLs todas 200 + cruzar con vercel.json antes de alarmar. Ver ROL del Guardia para el protocolo de correos de Search Console.

## Semana del 2026-10-12

- 🔧 **2026-10-12-01** · Contenido · 3 piezas del 9-oct construidas como preview  _(Implementador)_
  - _estado: preview · commit f46612795 · ⏳ por medir_
  - recién nacido ES (reescritura parcial + FAQ), atividades maternal PT (7 H2), hub de sueño PT. Noindex, sin enlazar. Regina dio 'va' el 12-oct.
- ⚠️ **2026-10-12-02** · SEO · Caída fuerte de tráfico Google semana 3-9 oct (-49.7%)  _(Medidor)_
  - Blog 1,644→692 clics. Empieza 2-3 oct, ANTES del retítulo del 7. Coincide con el September 2026 Spam Update. El 28d lo esconde. Congelar cambios masivos de plantilla.
- ⚠️ **2026-10-12-03** · A/B · A/B hero móvil no se puede leer (0 clics)  _(Medidor)_
  - _estado: pendiente_
  - El beacon del home solo escucha enlaces a app.kinedu.com; el hero va a webpromo. Tarea al Implementador: mandar conversion con variant al clic del hero y badges.
- 🔧 **2026-10-12-04** · Gift · In-App Message de Gift para premium (CleverTap) entregado  _(Claude)_
  - _estado: publicado · medir: 2026-11-15 · ⏳ por medir_
  - IAM full-screen EN/ES/PT con brand book, botón al web /gift con utm (inapp/iam/gift-premium) para trackear llegadas y ventas en /analytics. Escala a la caja de CleverTap.
  - **Resultado:** Publicadas el 15-oct con va de Regina (commit nuevo)
- 🔧 **2026-10-12-05** · Proceso · Bitácora de Marina creada  _(Claude)_
  - _estado: publicado · medir: 2026-10-19 · ✅ win_
  - Fuente única bitacora.jsonl + script bitacora.py (add/set/aprende/report) + tablero HTML en ~/Downloads/Marina-Avance. Enganchada a los roles: Implementador anota cada cambio, Medidor lo cierra con resultado+impacto y pega el avance en Slack los lunes.
  - **Resultado:** Sistema funcionando; 12 entradas y 7 aprendizajes sembrados del historial.
- ⚠️ **2026-10-12-06** · Conversión · Conversiones del 12-oct caen 65% con tráfico normal  _(Guardia)_
  - _medir: 2026-10-14_
  - Lunes 12-oct: 9 conversiones contra 34 el lunes 5 y promedio 26 en 7 días; domingo 11 con 8. Visitas 724, únicos 298, home 244 vistas (normal). Badges del hero 5 clics contra 15. Beacons vivos en el HTML, /api/track 200, sin cambios de código desde 7-oct. Clarity: rage clicks 46 contra 14 a 19 (29 de 3 sesiones en dos posts ES con muchas imágenes), errores de script 17 normal. Avisado en Slack ts 1791858898.201179. Si martes y miércoles siguen bajo 15, revisar llegada de eventos conversion a Supabase.
- 🔧 **2026-10-15-01** · Gift · Landing /gift mejorada: CTA naranja + confianza + sticky móvil (EN/ES/PT)  _(Claude)_
  - _estado: publicado · commit 30a812d18 · medir: 2026-10-22 · ⏳ por medir_
  - Tras ver 25 grabaciones de Clarity del in-app: CTA naranja 'Gift Kinedu now' en hero/planes/cierre, línea de confianza bajo el CTA (un solo pago · no se les cobra · no se renueva), CTA pegado en móvil, pulido móvil (menos hueco, chips, text-wrap:balance). Objetivo: que se queden y piquen.
- 📊 **2026-10-15-02** · Gift · Insight Clarity in-app: rebote alto + fuga en el checkout de webpromo  _(Claude)_
  - De 162 'clics' del in-app solo ~28 sesiones reales en /gift; dos grupos: rebotan en segundos (premium sin intención de regalar) y los que leen no pican o abandonan en el checkout de webpromo (la fuga grande, fuera de este repo). Orgánico engancha 30s vs 1.5s del in-app. Resumen IA de Clarity apunta a optimizar checkout + enganche inicial + audiencia.
- 💡 **2026-10-15-03** · Gift · Para el checkout de Gift medir y bajar fricción en webpromo (es donde muere la i  _(Marina)_
- 🔧 **2026-10-15-04** · A/B · Fix tracking A/B hero móvil (el botón iba a webpromo, no se medía)  _(Claude)_
  - _estado: publicado · commit 6f5d31b90 · medir: 2026-10-29 · ➖ neutral_
  - Hero medido aparte con variante; ab_view solo si localStorage ok; badges con variante. Las 1,000 vistas/variante cuentan desde hoy.
  - **Resultado:** Cerrado 27-oct con 2,067 vistas/variante (3 semanas): A 11.1% (118/1061) vs B 10.5% (106/1006), lift -5%, z -0.43, sin significancia. Por idioma: EN 11.7 vs 11.8, ES 11.1 vs 9.4, PT 7.4 vs 6.0. La ventaja de B del 20-oct (+58% con pocas vistas) se evaporo. Regina dejo el layout B fijo por preferencia y abrio el A/B de copy (herocopy).
  - **Aprendizaje:** Una ventaja temprana con pocas vistas (B +58% el 20-oct) desaparecio con 2,000 vistas/variante: no declarar ni insinuar ganador antes de la muestra minima.
- 🔧 **2026-10-15-05** · SEO · Fuera guiones largos del copy de plantilla del blog (3,418 posts)  _(Claude)_
  - _estado: publicado · commit edb9f2a49 · ✅ win_
  - Regla dura del jefe; coma en slim CTA/app CTA/footer EN-ES-PT, sin tocar cuerpo ni etiquetas de analytics.
  - **Resultado:** 0 guiones de plantilla restantes
- 🔧 **2026-10-16-01** · Landing · Clics muertos del hero a clic útil (título + imagen, móvil)  _(Claude)_
  - _estado: publicado · medir: 2026-10-29 · ⏳ por medir_
  - Heatmap Clarity: en móvil tocan el titular y la imagen del teléfono sin que hagan nada; ahora mandan al free trial, medidos como 'Hero — Visual tap' con variante.
- 🔧 **2026-10-16-02** · SEO · 301 de la única URL 404 con tráfico (sueño 8 meses PT)  _(Claude)_
  - _estado: publicado · commit 5706d1f06 · ✅ win_
  - De 1,000 páginas con tráfico GSC solo 1 rota (slug viejo do-sono rankeando #1); 301 a la viva de-sono. Las otras ~55 sin tráfico se dejan 404.
  - **Resultado:** Recupera #1 + 2 clics/50 impr
- 🔧 **2026-10-16-03** · A/B · A/B menú móvil del home (B = por secciones, acciones arriba)  _(Claude)_
  - _estado: publicado · commit 2e950e465 · medir: 2026-11-02 · ⏳ por medir_
  - Heatmap: hamburguesa #1 y ~46% abre y cierra sin elegir. B reconstruye el menú en EMPIEZA/EXPLORA/MÁS reusando links traducidos, solo móvil, sin tocar desktop. Mide menu_open/menu_click con variante. Verificado EN/ES/PT.

## Semana del 2026-10-05

- 🔧 **2026-10-06-01** · Landing · Contact us pasa de mailto a formulario con tracking  _(Claude)_
  - _estado: publicado · ✅ win_
  - Formulario en la página; el correo sale por Resend desde Web Promos (dominio verificado) a hello@kinedu.com. Masterclasses reenvía. Honeypot anti-spam.
  - **Resultado:** Probado extremo a extremo, recibido ok. Ahora se registra qué preguntan.
- 🔧 **2026-10-07-01** · Infra · Fix: Clarity ya no cachea el resultado vacío de un 429  _(Implementador)_
  - _estado: publicado · commit ce628d5c4 · ✅ win_
  - El recolector guardaba el 429 como caché del día y lo servía a todas las rutinas. Ahora solo cachea si las 3 llamadas traen datos.
  - **Resultado:** Clarity vuelve a bajar datos completos desde el 8-oct (archivos de 1.8-2.2 MB).
- 🔧 **2026-10-07-02** · SEO · Rec 1: títulos y metas del blog normalizados (3,462 páginas)  _(Implementador)_
  - _estado: publicado · commit f00d8128e · medir: 2026-11-03 · ⏳ por medir_
  - Sufijo ' | Kinedu' uniforme, 0 guiones largos, 60 descripciones reescritas, 10 posts con copy nuevo. Generador scripts/seo/retitle_blog.py idempotente.
  - **Resultado:** Títulos >60 car de 47% a 33%, mediana 59→54.
- 🔧 **2026-10-07-03** · Gift · Rec 2A: /gift pasa utm al checkout de Web Promos  _(Implementador)_
  - _estado: publicado · commit 4db1dcc88 · medir: 2026-10-14 · ⏳ por medir_
  - utm_source=gift-landing solo si la visita no trae utm propio (no pisa campañas). Clic al botón = tag giftcta=checkout en Clarity.
- 🔧 **2026-10-07-04** · Landing · Rec 3: menos fuentes y JS en home y blog  _(Implementador)_
  - _estado: publicado · commit f00d8128e · medir: 2026-11-03 · ➖ neutral_
  - Home sin Google Fonts (Proxima self-hosted pinta todo); translations.js 121KB partido por idioma (-23KB/post comprimido).
  - **Resultado:** Lighthouse móvil neutro dentro del ruido (±9 pts). Ahorro real: -23KB JS/post, -5 fuentes, -2 preconnect. CWV reales en GSC el 3-nov.
- 🔧 **2026-10-08-01** · Contenido · Pieza 1: reescritura primavera PT publicada  _(Implementador)_
  - _estado: publicado · commit f50d58e0e · medir: 2026-11-09 · ⏳ por medir_
  - pt/blog/atividades-primavera: de 712 a 2,843 palabras, 10 H2, FAQPage. Fecha de publicación conservada, Actualizado a hoy.
- 🔧 **2026-10-08-02** · Contenido · Pieza 3: mollera ES + moleira PT publicadas con 301  _(Implementador)_
  - _estado: publicado · commit f50d58e0e · medir: 2026-11-09 · ⏳ por medir_
  - 2 reescrituras (FAQ a 10/11) + 3 redirects 301 permanentes en vercel.json consolidando páginas del mismo tema.
