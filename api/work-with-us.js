// POST /api/work-with-us
// Solicitudes del formulario de kinedu.com/work-with-us  ->  Google Sheet + carpeta de Drive.
//
// Dos pasos posibles, los dos contra el webhook de Apps Script pegado a la hoja
// (scripts/work-with-us/sheet-webhook.gs). La URL del webhook vive en la variable
// WWU_SHEET_WEBHOOK de Vercel y NO en el repo (es público): quien la tenga puede
// escribir filas en la hoja.
//
//   { action: 'video', name, email, fileName, mime, size }
//       -> Apps Script abre una subida "resumable" en la carpeta de Drive y devuelve
//          su link; el navegador sube el archivo directo a Drive (el video nunca pasa
//          por Vercel, que solo acepta cuerpos de ~4.5 MB).
//   { name, email, country, birth, ..., videoId }
//       -> una fila en la hoja, con el link al video si lo hay.

const PLATFORMS = { 'Instagram': 'Instagram', 'TikTok': 'TikTok', 'YouTube': 'YouTube', 'Blog / website': 'Blog / sitio web', 'Other': 'Otra' };
const AUDIENCES = { 'Under 5k': 'Menos de 5k', '5k-25k': '5k a 25k', '25k-100k': '25k a 100k', '100k-500k': '100k a 500k', '500k+': 'Más de 500k' };
const LANGS = { 'English': 'Inglés', 'Español': 'Español', 'Português': 'Portugués', 'Other': 'Otro' };
const INTERESTS = { ads: 'Videos para anuncios de Kinedu', post: 'Publicar sobre Kinedu en su cuenta' };
const PAGE_LANGS = { en: 'EN', es: 'ES', pt: 'PT' };
const VIDEO_EXT = ['mp4', 'mov', 'm4v', 'webm', '3gp', '3g2', 'avi', 'mkv', 'hevc'];
const MAX_VIDEO_BYTES = 500 * 1024 * 1024;

// Texto de una línea: sin saltos ni caracteres de control, recortado.
const line = (v, max) => String(v == null ? '' : v).replace(/[\u0000-\u001f\u007f]+/g, ' ').replace(/\s+/g, ' ').trim().slice(0, max);
// Texto largo: conserva saltos de línea.
const block = (v, max) => String(v == null ? '' : v).replace(/[\u0000-\u0008\u000b\u000c\u000e-\u001f\u007f]+/g, ' ').trim().slice(0, max);
const validEmail = (e) => /^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(e);

// Fecha de nacimiento o de parto: AAAA-MM-DD, entre 7 años atrás y 10 meses adelante (con 2 días de margen por zonas horarias).
function validBirth(v, now = new Date()) {
  const m = /^(\d{4})-(\d{2})-(\d{2})$/.exec(String(v || ''));
  if (!m) return '';
  const d = new Date(Date.UTC(+m[1], +m[2] - 1, +m[3]));
  if (d.getUTCMonth() !== +m[2] - 1) return ''; // 2026-02-31 y similares
  const min = Date.UTC(now.getUTCFullYear() - 7, now.getUTCMonth(), now.getUTCDate() - 2);
  const max = Date.UTC(now.getUTCFullYear(), now.getUTCMonth() + 10, now.getUTCDate() + 2);
  return d.getTime() >= min && d.getTime() <= max ? m[0] : '';
}

// Lo que va a la hoja: las llaves son los encabezados de la pestaña "Solicitudes".
function parse(body) {
  const email = line(body.email, 160);
  const langs = (Array.isArray(body.langs) ? body.langs : []).map((l) => LANGS[l]).filter(Boolean);
  const interests = (Array.isArray(body.interests) ? body.interests : []).filter((i) => INTERESTS[i]);
  const wantsPost = interests.includes('post');
  const style = body.style === 'link' || body.style === 'video' ? body.style : '';
  const videoId = style === 'video' && /^[A-Za-z0-9_-]{10,200}$/.test(String(body.videoId || '')) ? String(body.videoId) : '';
  const styleLink = style === 'link' ? line(body.styleLink, 400) : '';

  const row = {
    'Nombre': line(body.name, 120),
    'Correo': email,
    'País': line(body.country, 80),
    'Bebé: nacimiento o parto': validBirth(body.birth),
    'Idiomas en los que crea': Array.from(new Set(langs)).join(', '),
    'Le interesa': Array.from(new Set(interests)).map((i) => INTERESTS[i]).join(', '),
    'Plataforma principal': wantsPost ? (PLATFORMS[body.platform] || '') : '',
    'Usuario / perfil': wantsPost ? line(body.handle, 200) : '',
    'Audiencia': wantsPost ? (AUDIENCES[body.audience] || '') : '',
    'Muestra': style === 'link' ? 'Portafolio / UGC' : style === 'video' ? 'Video de prueba' : '',
    'Link de la muestra': styleLink,
    'Tarifa por video': line(body.rate, 80),
    'Nota': block(body.note, 1500),
    'Idioma de la página': PAGE_LANGS[body.lang] || 'EN',
  };
  const ok = row['Nombre'] && validEmail(email) && row['País'] && row['Bebé: nacimiento o parto'] && interests.length &&
    (!wantsPost || (row['Plataforma principal'] && row['Usuario / perfil'] && row['Audiencia'])) &&
    ((style === 'link' && styleLink) || (style === 'video' && videoId)) && body.consent === true;
  return ok ? { row, videoId } : null;
}

// Pedido de link de subida para el video de prueba.
function parseVideo(body) {
  const name = line(body.name, 120);
  const email = line(body.email, 160);
  const size = Number(body.size);
  const mime = line(body.mime, 80).toLowerCase();
  let ext = (line(body.fileName, 200).toLowerCase().match(/\.([a-z0-9]{2,5})$/) || [])[1] || '';
  if (!VIDEO_EXT.includes(ext)) ext = mime === 'video/quicktime' ? 'mov' : mime === 'video/webm' ? 'webm' : 'mp4';
  const ok = name && validEmail(email) && Number.isFinite(size) && size > 0 && size <= MAX_VIDEO_BYTES && (!mime || mime.startsWith('video/'));
  return ok ? { name, email, size: Math.floor(size), mime: mime || 'video/mp4', ext } : null;
}

function allowedOrigin(origin) {
  if (!origin) return true; // clientes sin Origin (apps, pruebas del servidor)
  try {
    const h = new URL(origin).hostname;
    return /(^|\.)kinedu\.com$/i.test(h) || /\.vercel\.app$/i.test(h) || h === 'localhost' || h === '127.0.0.1';
  } catch (e) { return false; }
}

// Freno básico por IP (memoria de la instancia: suficiente contra un doble envío o un bot simple).
const HITS = new Map();
const WINDOW_MS = 60 * 60 * 1000;
function limited(key, max) {
  const now = Date.now();
  const list = (HITS.get(key) || []).filter((t) => now - t < WINDOW_MS);
  if (list.length >= max) { HITS.set(key, list); return true; }
  list.push(now); HITS.set(key, list);
  if (HITS.size > 5000) HITS.clear();
  return false;
}

async function callHook(hook, payload, ms) {
  const ctrl = new AbortController();
  const timer = setTimeout(() => ctrl.abort(), ms);
  try {
    // Apps Script contesta 302 hacia googleusercontent; fetch lo sigue solo.
    const r = await fetch(hook, { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(payload), redirect: 'follow', signal: ctrl.signal });
    const text = await r.text();
    let j = null;
    try { j = JSON.parse(text); } catch (e) { /* página de login u otro HTML: el webhook no es público */ }
    if (!r.ok || !j || j.ok !== true) throw new Error(`hook ${r.status}: ${text.slice(0, 200)}`);
    return j;
  } finally { clearTimeout(timer); }
}

module.exports = async function handler(req, res) {
  res.setHeader('Cache-Control', 'no-store');
  if (req.method !== 'POST') return res.status(405).json({ ok: false, error: 'method' });
  const origin = req.headers.origin;
  if (!allowedOrigin(origin)) return res.status(403).json({ ok: false, error: 'origin' });

  let body = req.body;
  try { if (typeof body === 'string') body = JSON.parse(body); } catch (e) { body = null; }
  if (!body || typeof body !== 'object') return res.status(400).json({ ok: false, error: 'invalid' });

  // Campo trampa: un humano no lo ve. Se contesta OK sin guardar nada.
  if (body.website) return res.status(200).json({ ok: true });

  const ip = String(req.headers['x-forwarded-for'] || req.headers['x-real-ip'] || '0.0.0.0').split(',')[0].trim();
  const hook = process.env.WWU_SHEET_WEBHOOK;

  if (body.action === 'video') {
    const v = parseVideo(body);
    if (!v) return res.status(400).json({ ok: false, error: 'invalid' });
    if (limited('v:' + ip, 6)) return res.status(429).json({ ok: false, error: 'rate' });
    if (!hook) return res.status(503).json({ ok: false, error: 'not_configured' });
    try {
      const j = await callHook(hook, { action: 'video', name: v.name, ext: v.ext, mime: v.mime, size: v.size, origin: origin || '' }, 15000);
      if (!/^https:\/\/www\.googleapis\.com\/upload\/drive\//.test(String(j.uploadUrl || ''))) throw new Error('sin uploadUrl');
      return res.status(200).json({ ok: true, uploadUrl: j.uploadUrl });
    } catch (err) {
      console.error('Work with us video error:', err && err.message);
      return res.status(502).json({ ok: false, error: 'drive' });
    }
  }

  const parsed = parse(body);
  if (!parsed) return res.status(400).json({ ok: false, error: 'invalid' });
  if (limited('r:' + ip, 5)) return res.status(429).json({ ok: false, error: 'rate' });
  if (!hook) return res.status(503).json({ ok: false, error: 'not_configured' });

  try {
    await callHook(hook, { action: 'row', fields: parsed.row, videoId: parsed.videoId }, 15000);
    return res.status(200).json({ ok: true });
  } catch (err) {
    console.error('Work with us error:', err && err.message);
    return res.status(502).json({ ok: false, error: 'sheet' });
  }
};
module.exports.parse = parse;
module.exports.parseVideo = parseVideo;
module.exports.validBirth = validBirth;
module.exports.allowedOrigin = allowedOrigin;
