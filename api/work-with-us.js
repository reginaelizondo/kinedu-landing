// POST /api/work-with-us
// Solicitudes del formulario de kinedu.com/work-with-us  ->  Google Sheet de Regina.
//
// El navegador manda los campos; aquí se validan y se reenvían al webhook de Apps Script
// pegado a la hoja (scripts/work-with-us/sheet-webhook.gs). La URL del webhook vive en la
// variable WWU_SHEET_WEBHOOK de Vercel y NO en el repo (es público): quien la tenga puede
// escribir filas en la hoja.
//
// Si la variable falta o la hoja no responde, se contesta 5xx y la página manda la solicitud
// por el camino de "Contact us" (correo a hello@kinedu.com), para no perder ninguna.

const AGES = {
  'Expecting': 'Esperando bebé',
  '0-3 months': '0 a 3 meses',
  '4-6 months': '4 a 6 meses',
  '7-12 months': '7 a 12 meses',
  '1-2 years': '1 a 2 años',
  '3-6 years': '3 a 6 años',
};
const PLATFORMS = { 'Instagram': 'Instagram', 'TikTok': 'TikTok', 'YouTube': 'YouTube', 'Blog / website': 'Blog / sitio web', 'Other': 'Otra' };
const AUDIENCES = { 'Under 5k': 'Menos de 5k', '5k-25k': '5k a 25k', '25k-100k': '25k a 100k', '100k-500k': '100k a 500k', '500k+': 'Más de 500k' };
const LANGS = { 'English': 'Inglés', 'Español': 'Español', 'Português': 'Portugués', 'Other': 'Otro' };
const PAGE_LANGS = { en: 'EN', es: 'ES', pt: 'PT' };

// Texto de una línea: sin saltos ni caracteres de control, recortado.
const line = (v, max) => String(v == null ? '' : v).replace(/[\u0000-\u001f\u007f]+/g, ' ').replace(/\s+/g, ' ').trim().slice(0, max);
// Texto largo: conserva saltos de línea.
const block = (v, max) => String(v == null ? '' : v).replace(/[\u0000-\u0008\u000b\u000c\u000e-\u001f\u007f]+/g, ' ').trim().slice(0, max);

function parse(body) {
  const email = line(body.email, 160);
  const langs = (Array.isArray(body.langs) ? body.langs : []).map((l) => LANGS[l]).filter(Boolean);
  const out = {
    name: line(body.name, 120),
    email,
    country: line(body.country, 80),
    babyAge: AGES[body.babyAge] || '',
    langs: Array.from(new Set(langs)).join(', '),
    platform: PLATFORMS[body.platform] || '',
    handle: line(body.handle, 200),
    audience: AUDIENCES[body.audience] || '',
    portfolio: line(body.portfolio, 300),
    note: block(body.note, 1500),
    pageLang: PAGE_LANGS[body.lang] || 'EN',
  };
  const ok = out.name && /^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email) && out.country && out.babyAge && out.platform && out.handle && out.audience && body.consent === true;
  return ok ? out : null;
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
const WINDOW_MS = 60 * 60 * 1000, MAX_PER_IP = 5;
function limited(ip) {
  const now = Date.now();
  const list = (HITS.get(ip) || []).filter((t) => now - t < WINDOW_MS);
  if (list.length >= MAX_PER_IP) { HITS.set(ip, list); return true; }
  list.push(now); HITS.set(ip, list);
  if (HITS.size > 5000) HITS.clear();
  return false;
}

async function sendToSheet(hook, row) {
  const ctrl = new AbortController();
  const timer = setTimeout(() => ctrl.abort(), 8000);
  try {
    // Apps Script contesta 302 hacia googleusercontent; fetch lo sigue solo.
    const r = await fetch(hook, { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(row), redirect: 'follow', signal: ctrl.signal });
    const text = await r.text();
    let j = null;
    try { j = JSON.parse(text); } catch (e) { /* página de login u otro HTML: el webhook no es público */ }
    if (!r.ok || !j || j.ok !== true) throw new Error(`sheet ${r.status}: ${text.slice(0, 160)}`);
  } finally { clearTimeout(timer); }
}

module.exports = async function handler(req, res) {
  res.setHeader('Cache-Control', 'no-store');
  if (req.method !== 'POST') return res.status(405).json({ ok: false, error: 'method' });
  if (!allowedOrigin(req.headers.origin)) return res.status(403).json({ ok: false, error: 'origin' });

  let body = req.body;
  try { if (typeof body === 'string') body = JSON.parse(body); } catch (e) { body = null; }
  if (!body || typeof body !== 'object') return res.status(400).json({ ok: false, error: 'invalid' });

  // Campo trampa: un humano no lo ve. Se contesta OK sin guardar nada.
  if (body.website) return res.status(200).json({ ok: true });

  const row = parse(body);
  if (!row) return res.status(400).json({ ok: false, error: 'invalid' });

  const ip = String(req.headers['x-forwarded-for'] || req.headers['x-real-ip'] || '0.0.0.0').split(',')[0].trim();
  if (limited(ip)) return res.status(429).json({ ok: false, error: 'rate' });

  const hook = process.env.WWU_SHEET_WEBHOOK;
  if (!hook) return res.status(503).json({ ok: false, error: 'not_configured' });

  try {
    await sendToSheet(hook, row);
    return res.status(200).json({ ok: true });
  } catch (err) {
    console.error('Work with us error:', err && err.message);
    return res.status(502).json({ ok: false, error: 'sheet' });
  }
};
module.exports.parse = parse;
module.exports.allowedOrigin = allowedOrigin;
