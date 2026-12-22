/**
 * Kinedu · Work with us  ->  esta hoja + carpeta de Drive de videos.
 *
 * Recibe lo que manda api/work-with-us.js (Vercel) desde kinedu.com/work-with-us:
 *   - action "video": abre una subida "resumable" en la carpeta de Drive y devuelve
 *     su link; el navegador sube el video directo a Drive.
 *   - action "row" (o el formato viejo, sin action): agrega una fila en "Solicitudes".
 *     Cada dato se escribe en la columna cuyo encabezado se llama igual, así que se
 *     pueden mover columnas sin romper nada (no renombres los encabezados).
 *
 * Instalación o actualización (desde la hoja):
 *   1. Extensiones > Apps Script. Borra todo y pega este archivo. Guarda.
 *   2. Con la función "autorizar" elegida arriba, da clic en Ejecutar y acepta
 *      los permisos (hoja, Drive y conexiones externas).
 *   3. Implementar > Administrar implementaciones > lápiz (Editar) >
 *      Versión: "Nueva versión" > Implementar. Así la URL /exec no cambia.
 *      (La primera vez: Implementar > Nueva implementación > Aplicación web,
 *      Ejecutar como: Yo, Quién tiene acceso: Cualquier usuario, y la URL va en
 *      la variable WWU_SHEET_WEBHOOK de Vercel.)
 */
var TAB = 'Solicitudes';
var FOLDER_ID = '1M2tt8ynDwDJ4JmoaEWwaZdMl1PDIRCib'; // carpeta work-with-us-aplicaciones
var TZ = 'America/Monterrey';
var MAX_BYTES = 500 * 1024 * 1024;
var BIRTH = 'Bebé: nacimiento o parto';
// Encabezados de la primera versión de la hoja: mientras no se renombren, se llenan igual.
var ALIAS = { 'Edad del bebé': BIRTH, 'Portafolio': 'Link de la muestra' };

// Correr una vez desde el editor para dar los permisos que usa el script.
function autorizar() {
  SpreadsheetApp.getActiveSpreadsheet().getName();
  // Prueba real: abre una subida en la carpeta (no crea ningún archivo).
  var r = startUpload({ name: 'Prueba de permisos', ext: 'mp4', mime: 'video/mp4', size: 1000 });
  if (!r.ok) throw new Error('Todavía no hay permiso para subir videos: ' + r.error);
  Logger.log('Listo: permisos dados.');
}

// No se llama nunca. Google decide los permisos leyendo el código: sin una función que
// ESCRIBA en Drive solo pide "drive.readonly" y la subida de videos contesta 403.
function permisoDeEscritura_() {
  DriveApp.createFile('permiso.txt', '');
}

function doPost(e) {
  try {
    var d = JSON.parse((e && e.postData && e.postData.contents) || '{}');
    if (d.action === 'video') return json(startUpload(d));
    return json(addRow(d));
  } catch (err) {
    return json({ ok: false, error: String(err) });
  }
}

// Para probar en el navegador que la implementación está viva.
function doGet() {
  return json({ ok: true, service: 'kinedu-work-with-us' });
}

function addRow(d) {
  var fields = d.fields || legacy(d);
  if (!fields['Correo'] || !fields['Nombre']) return { ok: false, error: 'missing' };
  if (d.videoId) fields['Link de la muestra'] = videoLink(String(d.videoId));
  var lock = LockService.getScriptLock();
  lock.waitLock(20000);
  try {
    var sheet = SpreadsheetApp.getActiveSpreadsheet().getSheetByName(TAB);
    if (!sheet) return { ok: false, error: 'no_tab' };
    var headers = sheet.getRange(1, 1, 1, sheet.getLastColumn()).getValues()[0];
    var row = headers.map(function (h) {
      h = String(h).trim();
      if (h === 'Fecha') return new Date();
      if (h === 'Estatus') return 'Nueva';
      var key = Object.prototype.hasOwnProperty.call(fields, h) ? h : (ALIAS[h] || h);
      var v = Object.prototype.hasOwnProperty.call(fields, key) ? fields[key] : '';
      if (key === BIRTH && /^\d{4}-\d{2}-\d{2}$/.test(v)) {
        var p = v.split('-');
        return new Date(+p[0], +p[1] - 1, +p[2]);
      }
      return safe(v);
    });
    sheet.appendRow(row);
    return { ok: true };
  } finally {
    try { lock.releaseLock(); } catch (e2) {}
  }
}

// Formato de la primera versión del formulario (por si llega algo mientras se publica la nueva).
function legacy(d) {
  return {
    'Nombre': d.name, 'Correo': d.email, 'País': d.country, 'Bebé: nacimiento o parto': d.babyAge,
    'Idiomas en los que crea': d.langs, 'Plataforma principal': d.platform, 'Usuario / perfil': d.handle,
    'Audiencia': d.audience, 'Link de la muestra': d.portfolio, 'Nota': d.note, 'Idioma de la página': d.pageLang
  };
}

// El video tiene que estar en la carpeta de aplicaciones; si no, no se acepta la fila.
function videoLink(id) {
  var f = DriveApp.getFileById(id);
  var parents = f.getParents();
  while (parents.hasNext()) {
    if (parents.next().getId() === FOLDER_ID) return f.getUrl();
  }
  throw new Error('video fuera de la carpeta');
}

// Abre la subida en Drive. El archivo se llama "Nombre - AAAA-MM-DD.ext".
function startUpload(d) {
  DriveApp.getFolderById(FOLDER_ID).getId(); // confirma acceso a la carpeta
  var size = Math.floor(Number(d.size));
  if (!(size > 0 && size <= MAX_BYTES)) return { ok: false, error: 'size' };
  var mime = /^video\/[\w.+-]+$/.test(String(d.mime)) ? String(d.mime) : 'video/mp4';
  var ext = /^[a-z0-9]{2,5}$/.test(String(d.ext)) ? String(d.ext) : 'mp4';
  var who = String(d.name || '').replace(/[\\\/:*?"<>|\r\n\t]+/g, ' ').replace(/\s+/g, ' ').trim().slice(0, 80) || 'Sin nombre';
  var fileName = who + ' - ' + Utilities.formatDate(new Date(), TZ, 'yyyy-MM-dd') + '.' + ext;
  var headers = {
    Authorization: 'Bearer ' + ScriptApp.getOAuthToken(),
    'X-Upload-Content-Type': mime,
    'X-Upload-Content-Length': String(size)
  };
  var origin = String(d.origin || '');
  if (/^https?:\/\/[^\/\s]+$/.test(origin)) headers.Origin = origin; // para que el navegador pueda subir (CORS)
  var url = 'https://www.googleapis.com/upload/drive/v3/files?uploadType=resumable&supportsAllDrives=true&fields=id';
  var opts = {
    method: 'post', contentType: 'application/json; charset=UTF-8', muteHttpExceptions: true, headers: headers,
    payload: JSON.stringify({ name: fileName, parents: [FOLDER_ID], mimeType: mime })
  };
  var r;
  try {
    r = UrlFetchApp.fetch(url, opts);
  } catch (err) {
    delete headers.Origin;
    r = UrlFetchApp.fetch(url, opts);
  }
  if (r.getResponseCode() !== 200) return { ok: false, error: 'drive ' + r.getResponseCode() + ' ' + r.getContentText().slice(0, 200) };
  var h = r.getAllHeaders();
  var loc = h.Location || h.location;
  return loc ? { ok: true, uploadUrl: loc } : { ok: false, error: 'no_location' };
}

// Lo que escribe la gente nunca debe correr como fórmula (=, +, -, @ al inicio).
function safe(v) {
  v = v == null ? '' : String(v);
  return /^[=+\-@]/.test(v) ? "'" + v : v;
}

function json(o) {
  return ContentService.createTextOutput(JSON.stringify(o)).setMimeType(ContentService.MimeType.JSON);
}
