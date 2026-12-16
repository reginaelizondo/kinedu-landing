/**
 * Kinedu · Work with us  ->  esta hoja.
 *
 * Recibe las solicitudes del formulario de kinedu.com/work-with-us (las manda
 * api/work-with-us.js desde Vercel) y agrega una fila por persona en la pestaña
 * "Solicitudes".
 *
 * Instalación (una sola vez, desde la hoja):
 *   1. Extensiones > Apps Script. Borra lo que haya y pega este archivo.
 *   2. Implementar > Nueva implementación > tipo "Aplicación web".
 *      Ejecutar como: Yo.   Quién tiene acceso: Cualquier usuario.
 *   3. Autoriza con tu cuenta y copia la URL que termina en /exec.
 *   4. En Vercel (proyecto de la landing) agrega la variable WWU_SHEET_WEBHOOK
 *      con esa URL y vuelve a desplegar.
 *
 * Si cambias este código, usa Implementar > Administrar implementaciones >
 * Editar > Versión nueva, para que la URL siga siendo la misma.
 */
var TAB = 'Solicitudes';

function doPost(e) {
  var lock = LockService.getScriptLock();
  try {
    lock.waitLock(20000);
    var d = JSON.parse((e && e.postData && e.postData.contents) || '{}');
    if (!d.email || !d.name) return json({ ok: false, error: 'missing' });
    var sheet = SpreadsheetApp.getActiveSpreadsheet().getSheetByName(TAB);
    if (!sheet) return json({ ok: false, error: 'no_tab' });
    sheet.appendRow([
      new Date(),
      safe(d.name), safe(d.email), safe(d.country), safe(d.babyAge), safe(d.langs),
      safe(d.platform), safe(d.handle), safe(d.audience), safe(d.portfolio),
      safe(d.note), safe(d.pageLang),
      'Nueva', ''
    ]);
    return json({ ok: true });
  } catch (err) {
    return json({ ok: false, error: String(err) });
  } finally {
    try { lock.releaseLock(); } catch (e2) {}
  }
}

// Para probar en el navegador que la implementación está viva.
function doGet() {
  return json({ ok: true, service: 'kinedu-work-with-us' });
}

// Lo que escribe la gente nunca debe correr como fórmula (=, +, -, @ al inicio).
function safe(v) {
  v = v == null ? '' : String(v);
  return /^[=+\-@]/.test(v) ? "'" + v : v;
}

function json(o) {
  return ContentService.createTextOutput(JSON.stringify(o)).setMimeType(ContentService.MimeType.JSON);
}
