# kinedu-landing

Sitio de kinedu.com: HTML estático, Vercel publica lo que llega a `main`. Marina, el agente que lo mejora, vive en `agente-landing/` y `scripts/agent/`. Las reglas de copy, de marca y de cómo se cambia el sitio están en `agente-landing/00-memoria/reglas.md`: léelas antes de tocar una página.

## Fotos: se miran antes de publicarlas (regla dura)
Ninguna foto entra al sitio, ni se cambia, sin haberla abierto y mirado. Nunca se elige por el nombre del archivo, el título o las palabras de búsqueda. Tener licencia no basta: tiene que ser apropiada para una marca familiar. La lista de banderas rojas está en `agente-landing/00-memoria/reglas.md`, sección "Fotos".
- Antes de publicar una página: `python3 scripts/agent/fotos_check.py pagina <archivo.html>`. Antes de subir fotos: `python3 scripts/agent/fotos_check.py archivos <fotos>`. Abre cada hoja que arma y mira cada foto.
- `scripts/imagenes/reemplazar_covers.py --apply` no aplica nada hasta que las fotos del lote se miraron (`--fotos-revisadas`).
- Solo fotos con licencia (Envato de la suscripción de Kinedu o propias de Kinedu), registradas en `scripts/imagenes/registro-covers.csv`.
- NUNCA una foto sin licencia: `python3 scripts/imagenes/auditar_licencias.py` tiene que salir en OK antes de publicar. Toda imagen nueva entra por `registro-covers.csv` (Envato) o por `scripts/imagenes/fotos-permitidas.csv` (propia de Kinedu, vista una por una, nunca por el nombre del archivo). En un clon nuevo: `cp scripts/hooks/pre-commit .git/hooks/pre-commit`.
- Con una bandera roja o una duda no se publica: se le pregunta a Paola.
