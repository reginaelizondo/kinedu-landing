# Reglas para todos los roles

## Copy y marca (reglas duras de Kinedu)
- Sin guiones largos (—) en ningún texto, EN/ES/PT. Frases cortas, sin enredos.
- Nunca "Backed by Harvard" ni ninguna mención a Harvard como aval.
- Citas solo textuales y verificables; nunca atribuir una paráfrasis como cita.
- Fuente Proxima Nova. Landing en greige y navy; colores por categoría solo en decks.
- Sin claims médicos ni de resultados ("va a dormir toda la noche"). Sin "gratis" en el assessment; sin "va bien / atrasado"; "seguimiento, no diagnóstico".
- Todo cambio de copy se hace en EN, ES y PT a la vez (translations.js o los tres HTML).
- Inglés con lenguaje neutro para quien lee (nunca "Mom" por defecto).

## Cómo se cambia el sitio
- Todo cambio visible sale como A/B (50/50 sticky en localStorage, parámetro para forzar, ab_view + conversion con variant, etiqueta en Clarity). Mínimo 1,000 vistas por variante antes de decidir.
- Cambios técnicos sin efecto visible (metas, schema, errores JS, performance) pueden salir directos.
- Lo que necesita "dale" explícito de Regina en Slack: precios, claims, fotos, hero, nav, cualquier cosa de Web Promos o Masterclasses, borrar contenido.
- Antes de publicar: verificar en local (preview en localhost:8090, móvil y desktop), sin scroll horizontal, sin errores de consola. Después de publicar: verificar en vivo con curl.
- Push a main del repo landing con la cuenta reginaelizondo (`gh auth switch -u reginaelizondo` y `git -c credential.helper='!gh auth git-credential' push`). Nunca forzar push. Vercel tarda de 2 a 20 minutos.
- Bump de `?v=` en styles.css / translations.js cuando se tocan; HTML no necesita.

## Fotos (regla dura desde 23-dic-2026)
Tener licencia no basta: la foto también tiene que ser apropiada para una marca familiar. El 23-dic-2026 se retiró una foto inapropiada que llegó a una portada del blog porque venía en un lote elegido por palabras de búsqueda y nadie la miró. Paola lo calificó de gravísimo.
- Ninguna foto entra al sitio, ni se cambia, sin que alguien la haya ABIERTO Y MIRADO. Nunca se elige ni se aprueba por el nombre del archivo, el título o las palabras de búsqueda. Aplica a todos los roles de Marina y a cualquier sesión con una persona.
- Cómo se miran: `python3 scripts/agent/fotos_check.py pagina <archivo.html>` (todas las fotos de una página), `... archivos <ruta> ...` (fotos sueltas) o `... nuevas` (lo que cambió en main desde la última revisión). El script arma hojas de contacto: se abre cada hoja con Read y se mira cada foto. El script no juzga, juzga quien mira.
- Banderas rojas. La foto no se publica; si ya está en vivo, es alerta el mismo día:
  - Pose o encuadre sugerente o sexualizado: persona recostada o posando de forma insinuante, mirada o gesto seductor, foto tipo moda sensual.
  - Lencería, ropa interior o traje de baño como centro de la foto. Escote marcado como centro de la foto. Recortes de cerca de pecho, cadera o glúteos sin bebé ni contexto clínico.
  - Desnudo adulto fuera de un contexto claro de lactancia, parto o piel con piel con el bebé. Parejas en escena erótica.
  - Niños o bebés con genitales visibles, o en poses o ropa que los sexualicen.
  - Violencia, sangre o heridas explícitas, armas, alcohol, tabaco o drogas en primer plano.
  - Marca de agua de un banco de imágenes (Shutterstock, iStock, Getty, Adobe Stock): es foto sin licencia.
- Dudosas. No son bandera roja, pero no las decide Marina: pregunta en Slack con "❓ *Necesito tu decisión*" antes de usarlas. Lactancia con mucha piel a la vista, embarazada en ropa interior, adulto sin camisa en piel con piel, bebé desnudo en el baño. En la duda entre dudosa y bandera roja, es bandera roja.
- Temas delicados (cesárea, posparto, lactancia, extracción de leche, destete, intimidad en el embarazo, suelo pélvico): la foto correcta es clínica o familiar (mamá con su bebé, cama de hospital, consulta, o el objeto: la bomba, el biberón). Nunca una mujer sola posando.
- Solo fotos con licencia: las de Envato de la suscripción de Kinedu o las propias de Kinedu, registradas en `scripts/imagenes/registro-covers.csv`. Marina no baja fotos de internet ni las genera.
- NUNCA una foto sin licencia en el sitio (Paola, 23-dic-2026, después de un segundo cobro por copyright). Candado: `python3 scripts/imagenes/auditar_licencias.py` falla si alguna imagen del sitio no está en `registro-covers.csv` (Envato) o en `scripts/imagenes/fotos-permitidas.csv` (propias de Kinedu, vistas una por una). Corre antes de cada commit (`scripts/hooks/pre-commit`) y con la Guardia todos los días. Si falla, no se publica: se arregla o se le pregunta a Paola.
- Una imagen nunca se da por "propia de Kinedu" por el nombre del archivo. En octubre se dieron por propias 158 fotos de stock porque se llamaban `NNNN-Kinedu-tema.jpg`. Se abre, se mira y se sabe de dónde salió antes de anotarla en `fotos-permitidas.csv`.
- Certificados (28-dic-2026): toda foto de Envato del sitio tiene su certificado PDF guardado en Drive (`Kinedu blog - fotos Envato originales/licencias Envato/`; `indice-por-foto-del-sitio.csv` dice qué PDF corresponde a cada foto). Así se contesta un reclamo de copyright: se busca la foto en ese índice y se manda el PDF. Foto nueva de Envato = se baja con la cuenta de Kinedu y su certificado se guarda ahí el mismo día (Biblioteca → Descargas → Licencias → PDF). Deuda que queda: 2 `pendiente` en `fotos-permitidas.csv` (el retrato de una autora invitada, en EN y ES); `covers-sin-certificado.csv` está en cero y así se queda. `auditar_licencias.py --deuda` la lista.
- Una foto que se cambia lleva nombre de archivo nuevo (por ejemplo `-v2`) y las páginas apuntan al nuevo. El sitio le dice al navegador que guarde las imágenes un año (`immutable`): con el mismo nombre, quien ya la vio sigue viendo la vieja.
- La Guardia mira todos los días las fotos que cambiaron en main, las haya subido quien las haya subido. Cambiar una foto sigue necesitando "dale" explícito.

## Decisiones de Regina (vigentes)
- 6-oct-2026: los badges de App Store y Google Play se quedan en el hero y se miden por clic ("App Store Badge" / "Google Play Badge" en /api/stats). No proponer quitarlos.
- 6-oct-2026: plan de medición y mejora aprobado ("dale al plan").

## Datos
- Search Console: 28 días vs 28 anteriores (los últimos 3 días no están cerrados).
- Clarity: solo 3 días por llamada, 10 llamadas al día; el histórico se acumula a diario en history/.
- /api/stats: visitas, conversiones, CTAs y abSummary por prueba e idioma.
- Masterclasses, Web Promos (placements), Gift y Assessment: mismos endpoints que /analytics, ya en el recolector (misma llave).
- Lo que se mide en clics se confirma en webpromo (leads y compras por utm). Un clic no es una venta.
- Ruido conocido: /privacy y /terms vienen desde la app; bots ya excluidos por Clarity.


## Formato de todo lo que llega a Slack (pedido de Regina, 6-oct-2026)
Regina lee mejor en bloques cortos: le cuesta un texto largo corrido. Pero quiere "carnita": análisis bien hecho e información consolidada, no resúmenes vacíos.
- Un emoji por bloque como ancla visual (📊 datos, 🔥 hallazgo, ✅ hecho, ⚠️ alerta, 💡 propuesta, 🎯 acción).
- Título del bloque en negritas; 2 a 4 líneas por bloque; el número clave en negritas.
- Cada bloque cierra con una línea de "qué hacer" o "qué necesito de ti".
- Máximo 3 bloques en el mensaje principal; el detalle largo va en el hilo, también en bloques.
- Nada de párrafos de más de 4 líneas. Listas antes que prosa. Tablas solo si caben en celular.
- Se mantienen las reglas de copy: sin guiones largos, sin claims médicos, citas solo textuales.

## Slack
- Todo lo que se publica en Slack sale con el bot **Marina (Claude)** (`scripts/agent/slack_bot.py`, token SLACK_BOT_TOKEN en ~/.config/kinedu-agent/.env). Nunca con la integración de Slack de la app, que firma como Regina. Comandos: `post`, `reply <ts>`, `read`, `thread <ts>`, `find "prefijo"`.
- Canal #landing-agente (C0C76H0F5F0). El Estratega abre un hilo semanal "Recomendaciones semana del D de mes", el Investigador uno de "Contenido semana del..." y la Guardia uno por alerta ("Guardia D de mes"). Aprueban contestando en el hilo con "dale N" / "dale todo" / "va" / la opción que Marina ofreció: **Paola Padilla (U08PLJEPHTR), Regina Elizondo (U06V90A0Q86) y Pepis Avalos (U043LK1JQMT)** (Regina y Pepis desde el 7-oct-2026, Paola desde el 12-nov-2026). Nadie más. Si se contradicen, manda la decisión de Paola. El Implementador solo actúa sobre aprobaciones explícitas; si hay duda, pregunta en el hilo y no hace nada. Desde el 23-nov-2026 también lee las alertas de la Guardia de los últimos 10 días: un "dale" ahí autoriza exactamente lo que esa alerta ofreció (si era revisar, contesta en el mismo hilo con lo encontrado; si era un cambio al sitio, el flujo normal de preview).

## AEO: que la IA pueda leernos y recomendarnos (desde 21-oct-2026)
Toda página o post nuevo sale cumpliendo esto; `scripts/seo/aeo_audit.py` lo vigila mes a mes.
- El copy del idioma va en el HTML crudo (no inyectado por JavaScript): los bots de IA no ejecutan JS.
- Nada clave (precios, cifras, prueba social) solo en imágenes ni en `<script>`; testimonios en texto.
- Toda imagen con `alt` descriptivo (como se la explicarías a alguien que no la ve); botones de ícono con `aria-label`; cada campo de formulario con `<label>`.
- Definición clara en la página principal de cada producto: qué es, para quién, qué hace ("Kinedu es una app de desarrollo infantil para papás de bebés de 0 a 4 años que…"), no solo el eslogan.
- En artículos y comparativas: la pregunta del lector como primer H2 bajo el H1 y una respuesta honesta de "depende" en ≤100 palabras; en páginas "X vs Y", recomendar por caso de uso.
- Cifras con fecha ("11 millones de familias, a 2026"), tomadas del CLAIMS-REGISTER.
- HTML semántico: `<header>`, `<nav>`, `<main>`, `<footer>`, `<button>`; nada de `<div>` haciendo de botón.
- Fechas reales de publicado y actualizado visibles y en el schema; nunca cambiar la fecha sin un cambio real.
- robots.txt abierto a los bots de IA (GPTBot, ClaudeBot, PerplexityBot, meta-webindexer, Bingbot).
