#!/usr/bin/env python3
"""Genera work-with-us.html (kinedu.com/work-with-us).

La página comparte head, navbar y footer con experts.html (se copian de ahí
para que no se desincronicen) y trae su propio contenido: hero + formulario
para creadores que quieren colaborar con Kinedu. Una sola URL para los tres
idiomas: el texto sale de translations.js (claves ww.*) con el idioma guardado,
o con ?lang=es|pt|en cuando se llega desde una página localizada.

El formulario manda a /api/work-with-us (api/work-with-us.js), que agrega una
fila en la Google Sheet de solicitudes vía el webhook de Apps Script
(scripts/work-with-us/sheet-webhook.gs). Si eso falla, la página manda la misma
solicitud por /masterclasses/api/contact (el camino de "Contact us": correo a
hello@kinedu.com) para no perderla.

Correr después de cambiar el nav/footer de experts.html o este archivo:
    python3 scripts/work-with-us/build.py
"""
import os, re

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
src = open(os.path.join(ROOT, "experts.html"), encoding="utf-8").read()


def cut(start_pat, end_pat, text=src):
    a = re.search(start_pat, text)
    b = re.search(end_pat, text[a.start():])
    assert a and b, (start_pat, end_pat)
    return text[a.start(): a.start() + b.end()]


tracking = cut(r'<script type="text/javascript">\(function\(c,l,a,r,i,t,y\)', r"fbq\('track', 'PageView'\);\s*</script>")
fouc = cut(r"<style>\.no-fouc", r'<link rel="stylesheet" href="styles\.css[^"]*">')
fouc = fouc.replace('href="styles.css', 'href="/styles.css')
bubs = cut(r'<div class="k-bubs"', r"</div>")
nav = cut(r"<nav class=\"navbar\" id=\"navbar\">", r"</nav>").replace('src="logo kinedu.png"', 'src="/logo kinedu.png"')
footer = cut(r'<footer class="footer">', r"</footer>")

V = "1216a"

HEAD = """<!DOCTYPE html>
<html lang="en">
<head><meta charset="utf-8">
%(tracking)s
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title data-i18n="ww.title">Work with us | Kinedu</title>
<meta name="description" content="Are you a parent or creator with a little one? Tell us about you and collaborate with Kinedu, the app for your baby's development.">
<link rel="canonical" href="https://www.kinedu.com/work-with-us">
<meta property="og:title" content="Work with Kinedu">
<meta property="og:description" content="Parents and creators: tell us about you and collaborate with Kinedu.">
<meta property="og:image" content="https://www.kinedu.com/og-image.png">
<meta property="og:url" content="https://www.kinedu.com/work-with-us">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Kinedu">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="Work with Kinedu">
<meta name="twitter:description" content="Parents and creators: tell us about you and collaborate with Kinedu.">
<meta name="twitter:image" content="https://www.kinedu.com/og-image.png">
<link rel="icon" href="/favicon.png" type="image/png">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<script>/* ?lang=es|pt|en (links desde páginas localizadas) fija el idioma antes de que cargue script.js */
(function(){try{var m=/[?&]lang=(en|es|pt)\\b/.exec(location.search);if(m)localStorage.setItem('kinedu-lang',m[1]);}catch(e){}})();</script>
%(fouc)s
<style>
.ww-hero{padding:150px 24px 34px;text-align:center;background:#FBFAF8;position:relative;overflow:hidden}
.ww-hero::before,.ww-hero::after{content:'';position:absolute;border-radius:999px;pointer-events:none}
.ww-hero::before{width:460px;height:460px;left:-190px;top:-170px;background:#087BF3;opacity:.05}
.ww-hero::after{width:400px;height:400px;right:-170px;top:-120px;background:#F9BA48;opacity:.07}
.ww-tag{position:relative;display:inline-block;font-size:.8rem;font-weight:700;letter-spacing:.09em;text-transform:uppercase;color:#087BF3;margin-bottom:16px}
.ww-hero h1{position:relative;font-family:'Proxima Nova','Plus Jakarta Sans',sans-serif;font-size:clamp(2rem,5vw,3.2rem);font-weight:800;letter-spacing:-.03em;line-height:1.1;color:#081B46;max-width:820px;margin:0 auto 18px;text-wrap:balance}
.ww-hero h1 em{font-style:normal;position:relative;display:inline-block;z-index:0}
.ww-hero h1 em::after{content:'';position:absolute;left:-.06em;right:-.06em;bottom:.06em;height:.34em;background:rgba(255,189,21,.34);border-radius:3px;z-index:-1}
.ww-hero p{position:relative;font-size:1.08rem;color:#52607A;max-width:620px;margin:0 auto 26px;line-height:1.65;text-wrap:pretty}
.ww-btn{position:relative;display:inline-flex;align-items:center;justify-content:center;height:54px;padding:0 30px;border-radius:999px;border:0;background:#E57339;color:#fff;font:inherit;font-weight:700;font-size:1rem;text-decoration:none;cursor:pointer;box-shadow:0 8px 22px -6px rgba(229,115,57,.5);transition:background .15s,transform .15s}
.ww-btn:hover{background:#D5632B;transform:translateY(-1px)}
.ww-btn:focus-visible{outline:3px solid #087BF3;outline-offset:3px}
.ww-btn[disabled]{opacity:.65;cursor:default;transform:none}
.ww-main{background:#FBFAF8;padding:26px 20px 90px}
.ww-vals{max-width:980px;margin:0 auto 40px;display:grid;grid-template-columns:repeat(3,1fr);gap:16px}
.ww-val{background:#fff;border:1px solid #ECE6DC;border-radius:18px;padding:22px}
.ww-val h3{margin:0 0 6px;font-size:1.02rem;font-weight:800;color:#081B46}
.ww-val p{margin:0;font-size:.95rem;color:#52607A;line-height:1.55}
.ww-card{max-width:760px;margin:0 auto;background:#fff;border:1px solid #ECE6DC;border-radius:26px;box-shadow:0 14px 40px rgba(8,27,70,.07);padding:36px;scroll-margin-top:110px}
.ww-card h2{margin:0 0 6px;font-size:clamp(1.4rem,3.2vw,1.8rem);font-weight:800;letter-spacing:-.02em;color:#081B46}
.ww-card .ww-fsub{margin:0 0 26px;color:#52607A;font-size:.98rem}
.ww-grid{display:grid;grid-template-columns:1fr 1fr;gap:18px}
.ww-field{display:flex;flex-direction:column;gap:7px;min-width:0}
.ww-field.full{grid-column:1/-1}
.ww-field label,.ww-legend{font-size:.86rem;font-weight:700;color:#081B46}
.ww-opt{font-weight:500;color:#8A93A3}
.ww-card input[type=text],.ww-card input[type=email],.ww-card input[type=url],.ww-card select,.ww-card textarea{font:inherit;font-size:16px;color:#1A1D2E;background:#FBFAF8;border:1.5px solid #E3E6EE;border-radius:12px;padding:12px 14px;width:100%%;box-sizing:border-box}
.ww-card textarea{min-height:92px;resize:vertical}
.ww-card input:focus,.ww-card select:focus,.ww-card textarea:focus{outline:none;border-color:#087BF3;background:#fff}
.ww-chips{display:flex;flex-wrap:wrap;gap:9px}
.ww-chip{display:inline-flex;align-items:center;gap:7px;border:1.5px solid #E3E6EE;border-radius:999px;padding:8px 14px;font-size:.92rem;font-weight:600;color:#1A1D2E;background:#FBFAF8;cursor:pointer}
.ww-chip input{accent-color:#087BF3;margin:0}
.ww-consent{grid-column:1/-1;display:flex;gap:11px;align-items:flex-start;font-size:.88rem;color:#52607A;line-height:1.5}
.ww-consent input{width:18px;height:18px;margin-top:2px;accent-color:#087BF3;flex:none}
.ww-consent a{color:#087BF3}
.ww-hp{position:absolute;left:-9999px;top:-9999px;height:0;width:0;opacity:0}
.ww-err{grid-column:1/-1;display:none;background:#FDEBD8;color:#B4531F;border-radius:10px;padding:10px 14px;font-size:.9rem}
.ww-submit{grid-column:1/-1}
.ww-submit .ww-btn{width:100%%}
.ww-ok{display:none;text-align:center;padding:20px 6px}
.ww-ok .ww-ico{width:62px;height:62px;border-radius:50%%;background:#E4F6E7;color:#23803A;font-size:30px;line-height:62px;margin:0 auto 16px;font-weight:800}
.ww-ok h2{margin:0 0 8px}
.ww-ok p{color:#52607A;max-width:46ch;margin:0 auto;line-height:1.6}
.ww-msg{display:none}
@media (max-width:760px){
  .ww-hero{padding:118px 20px 26px}
  .ww-vals{grid-template-columns:1fr}
  .ww-grid{grid-template-columns:1fr}
  .ww-card{padding:26px 20px}
}
</style>
</head>
<body>
%(bubs)s

    <!-- NAVBAR -->
    %(nav)s

    <header class="ww-hero">
        <span class="ww-tag" data-i18n="ww.eyebrow">Work with us</span>
        <h1 data-i18n="ww.h1" data-i18n-html>Have a baby between 0 and 6 months? <em>Create with Kinedu.</em></h1>
        <p data-i18n="ww.sub">We are looking for moms, dads and creators who want to share real moments of play and learning with their little one. Tell us about you and we will write to you when a project fits.</p>
        <a class="ww-btn" href="#apply" data-i18n="ww.cta" data-cta="Work with us: hero">Leave my info</a>
    </header>

    <main class="ww-main">
        <div class="ww-vals">
            <div class="ww-val"><h3 data-i18n="ww.v1.t">Real moments</h3><p data-i18n="ww.v1.d">Play, routines and little wins with your baby, the way they really happen at home.</p></div>
            <div class="ww-val"><h3 data-i18n="ww.v2.t">In your language</h3><p data-i18n="ww.v2.d">We work with creators in English, Spanish and Portuguese.</p></div>
            <div class="ww-val"><h3 data-i18n="ww.v3.t">We reach out to you</h3><p data-i18n="ww.v3.d">Leave your info once. When a project fits your profile, our team writes to you.</p></div>
        </div>

        <section class="ww-card" id="apply">
            <form id="wwForm" novalidate>
                <h2 data-i18n="ww.form.title">Tell us about you</h2>
                <p class="ww-fsub" data-i18n="ww.form.sub">It takes about a minute.</p>
                <div class="ww-grid">
                    <div class="ww-field"><label for="ww-name" data-i18n="ww.f.name">Full name</label><input id="ww-name" name="name" type="text" autocomplete="name" required></div>
                    <div class="ww-field"><label for="ww-email" data-i18n="ww.f.email">Email</label><input id="ww-email" name="email" type="email" autocomplete="email" required></div>
                    <div class="ww-field"><label for="ww-country" data-i18n="ww.f.country">Country</label><input id="ww-country" name="country" type="text" autocomplete="country-name" required></div>
                    <div class="ww-field"><label for="ww-age" data-i18n="ww.f.babyAge">Your baby's age</label>
                        <select id="ww-age" name="babyAge" required>
                            <option value="" selected disabled data-i18n="ww.f.select">Select one</option>
                            <option value="Expecting" data-i18n="ww.age.expecting">Expecting</option>
                            <option value="0-3 months" data-i18n="ww.age.0_3">0 to 3 months</option>
                            <option value="4-6 months" data-i18n="ww.age.4_6">4 to 6 months</option>
                            <option value="7-12 months" data-i18n="ww.age.7_12">7 to 12 months</option>
                            <option value="1-2 years" data-i18n="ww.age.1_2">1 to 2 years</option>
                            <option value="3-6 years" data-i18n="ww.age.3_6">3 to 6 years</option>
                        </select>
                    </div>
                    <div class="ww-field full"><span class="ww-legend" data-i18n="ww.f.langs">Languages you create in</span>
                        <div class="ww-chips">
                            <label class="ww-chip"><input type="checkbox" name="langs" value="English">English</label>
                            <label class="ww-chip"><input type="checkbox" name="langs" value="Español">Español</label>
                            <label class="ww-chip"><input type="checkbox" name="langs" value="Português">Português</label>
                            <label class="ww-chip"><input type="checkbox" name="langs" value="Other"><span data-i18n="ww.lang.other">Other</span></label>
                        </div>
                    </div>
                    <div class="ww-field"><label for="ww-platform" data-i18n="ww.f.platform">Main platform</label>
                        <select id="ww-platform" name="platform" required>
                            <option value="" selected disabled data-i18n="ww.f.select">Select one</option>
                            <option value="Instagram">Instagram</option>
                            <option value="TikTok">TikTok</option>
                            <option value="YouTube">YouTube</option>
                            <option value="Blog / website" data-i18n="ww.plat.blog">Blog or website</option>
                            <option value="Other" data-i18n="ww.plat.other">Other</option>
                        </select>
                    </div>
                    <div class="ww-field"><label for="ww-handle" data-i18n="ww.f.handle">Username or profile link</label><input id="ww-handle" name="handle" type="text" autocomplete="off" required></div>
                    <div class="ww-field"><label for="ww-audience" data-i18n="ww.f.audience">Audience size</label>
                        <select id="ww-audience" name="audience" required>
                            <option value="" selected disabled data-i18n="ww.f.select">Select one</option>
                            <option value="Under 5k" data-i18n="ww.aud.1">Under 5k</option>
                            <option value="5k-25k" data-i18n="ww.aud.2">5k to 25k</option>
                            <option value="25k-100k" data-i18n="ww.aud.3">25k to 100k</option>
                            <option value="100k-500k" data-i18n="ww.aud.4">100k to 500k</option>
                            <option value="500k+" data-i18n="ww.aud.5">More than 500k</option>
                        </select>
                    </div>
                    <div class="ww-field"><label for="ww-portfolio"><span data-i18n="ww.f.portfolio">Portfolio or best work (link)</span> <span class="ww-opt">(<span data-i18n="ww.f.optional">optional</span>)</span></label><input id="ww-portfolio" name="portfolio" type="text" inputmode="url" autocomplete="off"></div>
                    <div class="ww-field full"><label for="ww-note"><span data-i18n="ww.f.note">Anything else you want us to know?</span> <span class="ww-opt">(<span data-i18n="ww.f.optional">optional</span>)</span></label><textarea id="ww-note" name="note"></textarea></div>
                    <input class="ww-hp" type="text" name="website" tabindex="-1" autocomplete="off" aria-hidden="true">
                    <label class="ww-consent"><input type="checkbox" id="ww-consent" required><span><span data-i18n="ww.consent">I agree that Kinedu may store this information and contact me about collaborating.</span> <a href="/privacy" data-i18n="ww.privacy" data-i18n-href="footer.privacyUrl" target="_blank" rel="noopener">Privacy Policy</a></span></label>
                    <div class="ww-err" id="wwErr" role="alert"></div>
                    <div class="ww-submit"><button type="submit" class="ww-btn" id="wwBtn"><span data-i18n="ww.submit">Send my info</span></button></div>
                </div>
            </form>
            <div class="ww-ok" id="wwOk" role="status">
                <div class="ww-ico">&#10003;</div>
                <h2 data-i18n="ww.ok.title">Thank you! We got your info.</h2>
                <p data-i18n="ww.ok.body">If a project fits your profile, our partnerships team will write to the email you shared.</p>
            </div>
            <!-- textos que usa el script (los traduce el mismo sistema i18n) -->
            <span class="ww-msg" id="wwMsgRequired" data-i18n="ww.err.required">Please complete the required fields and accept the consent.</span>
            <span class="ww-msg" id="wwMsgSend" data-i18n="ww.err.send">We could not send it. Please try again in a moment, or write to hello@kinedu.com.</span>
            <span class="ww-msg" id="wwMsgSending" data-i18n="ww.sending">Sending…</span>
        </section>
    </main>

    <script src="/translations.js?v=%(v)s" defer></script>
    <script src="/script.js?v=0851a" defer></script>
    <script>
    (function () {
      var form = document.getElementById('wwForm'), err = document.getElementById('wwErr'), btn = document.getElementById('wwBtn');
      function txt(id) { return document.getElementById(id).textContent; }
      function track(label) { try { navigator.sendBeacon('/api/track', JSON.stringify({ page: location.pathname, lang: document.documentElement.lang || 'en', event: 'conversion', cta: label })); } catch (e) {} }
      function showErr(msg) { err.textContent = msg; err.style.display = 'block'; }
      form.addEventListener('submit', function (e) {
        e.preventDefault();
        err.style.display = 'none';
        var f = form.elements;
        var name = f.name.value.trim(), email = f.email.value.trim(), country = f.country.value.trim(), handle = f.handle.value.trim();
        var langs = Array.prototype.filter.call(form.querySelectorAll('input[name=langs]'), function (c) { return c.checked; }).map(function (c) { return c.value; });
        var okMail = /^[^\\s@]+@[^\\s@]+\\.[^\\s@]+$/.test(email);
        if (!name || !okMail || !country || !handle || !f.babyAge.value || !f.platform.value || !f.audience.value || !document.getElementById('ww-consent').checked) {
          showErr(txt('wwMsgRequired')); return;
        }
        var lang = document.documentElement.lang || 'en';
        var data = { name: name, email: email, country: country, babyAge: f.babyAge.value, langs: langs, platform: f.platform.value,
          handle: handle, audience: f.audience.value, portfolio: f.portfolio.value.trim(), note: f.note.value.trim(),
          consent: true, website: f.website.value, lang: lang, page: location.href };
        var label = btn.innerHTML;
        btn.disabled = true; btn.textContent = txt('wwMsgSending');
        function fail() { btn.disabled = false; btn.innerHTML = label; showErr(txt('wwMsgSend')); track('Work with us: send failed'); }
        function ok(via) {
          track('Work with us: sent' + (via ? ' (' + via + ')' : ''));
          form.style.display = 'none';
          document.getElementById('wwOk').style.display = 'block';
          document.getElementById('apply').scrollIntoView({ behavior: 'smooth', block: 'start' });
        }
        function post(url, body) {
          var ctrl = window.AbortController ? new AbortController() : null;
          var timer = setTimeout(function () { if (ctrl) ctrl.abort(); }, 12000);
          return fetch(url, { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(body), signal: ctrl ? ctrl.signal : undefined })
            .then(function (r) { clearTimeout(timer); return r.json().catch(function () { return null; }).then(function (d) { return { status: r.status, ok: r.ok && !!d && d.ok === true }; }); },
                  function () { clearTimeout(timer); return { status: 0, ok: false }; });
        }
        /* Respaldo: el camino de "Contact us" (correo a hello@kinedu.com). Solo si la hoja no respondió. */
        function viaEmail() {
          var message = [
            'WORK WITH US (kinedu.com/work-with-us)',
            'Nombre: ' + name,
            'Correo: ' + email,
            'País: ' + country,
            'Edad del bebé: ' + data.babyAge,
            'Idiomas en los que crea: ' + (langs.join(', ') || '(no indicó)'),
            'Plataforma principal: ' + data.platform,
            'Usuario / perfil: ' + handle,
            'Audiencia: ' + data.audience,
            'Portafolio: ' + (data.portfolio || '(no indicó)'),
            'Idioma de la página: ' + lang,
            '',
            'Nota: ' + (data.note || '(sin nota)')
          ].join('\\n');
          return post('/masterclasses/api/contact', { name: 'Work with us · ' + name, email: email, message: message, website: data.website, page: location.href, lang: lang });
        }
        post('/api/work-with-us', data).then(function (r) {
          if (r.ok) return ok('');
          if (r.status === 400) { btn.disabled = false; btn.innerHTML = label; return showErr(txt('wwMsgRequired')); }
          if (r.status === 429) return fail();
          return viaEmail().then(function (r2) { return r2.ok ? ok('email') : fail(); });
        });
      });
    })();
    </script>
%(footer)s
</body>
</html>
""" % dict(tracking=tracking, fouc=fouc, bubs=bubs, nav=nav, footer=footer, v=V)

assert "—" not in re.sub(r"<script[\s\S]*?</script>|<style[\s\S]*?</style>|<nav[\s\S]*?</nav>|<footer[\s\S]*?</footer>", "", HEAD.split("<body>")[1]), "raya larga en el copy"
open(os.path.join(ROOT, "work-with-us.html"), "w", encoding="utf-8").write(HEAD)
print("work-with-us.html: %d KB" % (len(HEAD.encode("utf-8")) // 1024))
