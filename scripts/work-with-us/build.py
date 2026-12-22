#!/usr/bin/env python3
"""Genera work-with-us.html (kinedu.com/work-with-us).

La página comparte head, navbar y footer con experts.html (se copian de ahí
para que no se desincronicen) y trae su propio contenido: hero + formulario
para creadores que quieren colaborar con Kinedu. Una sola URL para los tres
idiomas: el texto sale de translations.js (claves ww.*) con el idioma guardado,
o con ?lang=es|pt|en cuando se llega desde una página localizada.

El formulario manda a /api/work-with-us (api/work-with-us.js), que agrega una
fila en la Google Sheet de solicitudes vía el webhook de Apps Script
(scripts/work-with-us/sheet-webhook.gs). Si la persona graba o sube un video de
prueba, primero se pide a la misma API un link de subida (Apps Script abre una
subida "resumable" en la carpeta de Drive) y el navegador sube el archivo
directo a Drive; luego se manda la fila con el id del video.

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

V = "1217w"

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
.ww-card input[type=text],.ww-card input[type=email],.ww-card input[type=url],.ww-card input[type=date],.ww-card select,.ww-card textarea{font:inherit;font-size:16px;color:#1A1D2E;background:#FBFAF8;border:1.5px solid #E3E6EE;border-radius:12px;padding:12px 14px;width:100%%;box-sizing:border-box}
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
.ww-ok{display:none;text-align:center;margin-top:22px;padding:26px 18px;background:#EEF9F0;border:1.5px solid #BFE5C8;border-radius:18px;outline:none}
.ww-sent .ww-grid{opacity:.45;pointer-events:none}
.ww-ok .ww-ico{width:62px;height:62px;border-radius:50%%;background:#E4F6E7;color:#23803A;font-size:30px;line-height:62px;margin:0 auto 16px;font-weight:800}
.ww-ok h2{margin:0 0 8px;text-wrap:balance}
.ww-ok p{color:#52607A;max-width:46ch;margin:0 auto;line-height:1.6}
.ww-msg{display:none}
.ww-hide{display:none!important}
.ww-hint{font-size:.84rem;color:#8A93A3;font-weight:500}
.ww-box{grid-column:1/-1;display:grid;grid-template-columns:1fr 1fr;gap:18px;padding:18px;border:1.5px dashed #E3E6EE;border-radius:16px;background:#FDFCFA}
.ww-box .ww-field.full{grid-column:1/-1}
.ww-howto{margin:0;font-size:.93rem;color:#52607A;line-height:1.55;background:#F1F6FE;border-radius:12px;padding:12px 14px;text-wrap:pretty}
.ww-vbtns{display:flex;flex-wrap:wrap;gap:10px}
.ww-btn2{display:inline-flex;align-items:center;justify-content:center;gap:8px;height:46px;padding:0 20px;border-radius:999px;border:1.5px solid #087BF3;background:#fff;color:#087BF3;font:inherit;font-weight:700;font-size:.95rem;cursor:pointer}
.ww-btn2.primary{background:#087BF3;color:#fff}
.ww-file{position:absolute;width:1px;height:1px;opacity:0;overflow:hidden;pointer-events:none}
.ww-vstat{display:none;font-size:.9rem;color:#23803A;font-weight:700;word-break:break-word}
.ww-prog{display:none;grid-column:1/-1;height:8px;border-radius:99px;background:#ECE6DC;overflow:hidden}
.ww-prog i{display:block;height:100%%;width:0;background:#087BF3;transition:width .2s}
@media (max-width:760px){
  .ww-hero{padding:118px 20px 26px}
  .ww-vals{grid-template-columns:1fr}
  .ww-grid,.ww-box{grid-template-columns:1fr}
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
        <p data-i18n="ww.sub">We’re looking for moms and dads who feel at home on camera. Leave your info and a short video, and if your style fits a project, we’ll reach out.</p>
        <a class="ww-btn" href="#apply" data-i18n="ww.cta" data-cta="Work with us: hero">Leave my info</a>
    </header>

    <main class="ww-main">
        <div class="ww-vals">
            <div class="ww-val"><h3 data-i18n="ww.v1.t">Natural on camera</h3><p data-i18n="ww.v1.d">You don’t need followers, just feel comfortable talking to the camera.</p></div>
            <div class="ww-val"><h3 data-i18n="ww.v2.t">In your language</h3><p data-i18n="ww.v2.d">We work with creators in English, Spanish and Portuguese.</p></div>
            <div class="ww-val"><h3 data-i18n="ww.v3.t">We reach out to you</h3><p data-i18n="ww.v3.d">Leave your info once. When a project fits your profile, our team writes to you.</p></div>
        </div>

        <section class="ww-card" id="apply">
            <form id="wwForm" novalidate>
                <h2 data-i18n="ww.form.title">Tell us about you</h2>
                <p class="ww-fsub" data-i18n="ww.form.sub">It takes a few minutes.</p>
                <div class="ww-grid">
                    <div class="ww-field"><label for="ww-name" data-i18n="ww.f.name">Full name</label><input id="ww-name" name="name" type="text" autocomplete="name" required></div>
                    <div class="ww-field"><label for="ww-email" data-i18n="ww.f.email">Email</label><input id="ww-email" name="email" type="email" autocomplete="email" required></div>
                    <div class="ww-field"><label for="ww-country" data-i18n="ww.f.country">Country</label><input id="ww-country" name="country" type="text" autocomplete="country-name" required></div>
                    <div class="ww-field"><label for="ww-birth" data-i18n="ww.f.birth">Baby’s birth or due date</label><input id="ww-birth" name="birth" type="date" required></div>
                    <div class="ww-field full"><span class="ww-legend" data-i18n="ww.f.langs">Languages you create in</span>
                        <div class="ww-chips">
                            <label class="ww-chip"><input type="checkbox" name="langs" value="English">English</label>
                            <label class="ww-chip"><input type="checkbox" name="langs" value="Español">Español</label>
                            <label class="ww-chip"><input type="checkbox" name="langs" value="Português">Português</label>
                            <label class="ww-chip"><input type="checkbox" name="langs" value="Other"><span data-i18n="ww.lang.other">Other</span></label>
                        </div>
                    </div>
                    <div class="ww-field full"><span class="ww-legend"><span data-i18n="ww.f.interest">What are you interested in?</span> <span class="ww-hint" data-i18n="ww.f.interestHint">You can choose both.</span></span>
                        <div class="ww-chips">
                            <label class="ww-chip"><input type="checkbox" name="interests" value="ads" id="ww-int-ads"><span data-i18n="ww.int.ads">Making videos for Kinedu’s ads</span></label>
                            <label class="ww-chip"><input type="checkbox" name="interests" value="post" id="ww-int-post"><span data-i18n="ww.int.post">Posting about Kinedu on my account</span></label>
                        </div>
                    </div>
                    <div class="ww-box ww-hide" id="wwCreator">
                        <div class="ww-field"><label for="ww-platform" data-i18n="ww.f.platform">Main platform</label>
                            <select id="ww-platform" name="platform">
                                <option value="" selected disabled data-i18n="ww.f.select">Select one</option>
                                <option value="Instagram">Instagram</option>
                                <option value="TikTok">TikTok</option>
                                <option value="YouTube">YouTube</option>
                                <option value="Blog / website" data-i18n="ww.plat.blog">Blog or website</option>
                                <option value="Other" data-i18n="ww.plat.other">Other</option>
                            </select>
                        </div>
                        <div class="ww-field"><label for="ww-handle" data-i18n="ww.f.handle">Username or profile link</label><input id="ww-handle" name="handle" type="text" autocomplete="off"></div>
                        <div class="ww-field"><label for="ww-audience" data-i18n="ww.f.audience">Audience size</label>
                            <select id="ww-audience" name="audience">
                                <option value="" selected disabled data-i18n="ww.f.select">Select one</option>
                                <option value="Under 5k" data-i18n="ww.aud.1">Under 5k</option>
                                <option value="5k-25k" data-i18n="ww.aud.2">5k to 25k</option>
                                <option value="25k-100k" data-i18n="ww.aud.3">25k to 100k</option>
                                <option value="100k-500k" data-i18n="ww.aud.4">100k to 500k</option>
                                <option value="500k+" data-i18n="ww.aud.5">More than 500k</option>
                            </select>
                        </div>
                    </div>
                    <div class="ww-field full"><span class="ww-legend" data-i18n="ww.f.style">Show us your style</span>
                        <div class="ww-chips">
                            <label class="ww-chip"><input type="radio" name="style" value="link"><span data-i18n="ww.style.link">I have UGC videos or a portfolio</span></label>
                            <label class="ww-chip"><input type="radio" name="style" value="video"><span data-i18n="ww.style.video">I don’t, I’ll record a test</span></label>
                        </div>
                    </div>
                    <div class="ww-box ww-hide" id="wwLinkBox">
                        <div class="ww-field full"><label for="ww-stylelink" data-i18n="ww.f.styleLink">Link to your videos or portfolio</label><input id="ww-stylelink" name="styleLink" type="text" inputmode="url" autocomplete="off"></div>
                    </div>
                    <div class="ww-box ww-hide" id="wwVideoBox">
                        <div class="ww-field full">
                            <p class="ww-howto" data-i18n="ww.video.howto">Record 30 to 60 seconds, vertical, talking to the camera: who you are, how old your baby is, and one thing you love doing together. Your baby can be in it. No editing needed.</p>
                            <div class="ww-vbtns">
                                <label class="ww-btn2 primary" for="ww-vrec"><span data-i18n="ww.video.record">Record video</span></label>
                                <label class="ww-btn2" for="ww-vup"><span data-i18n="ww.video.upload">Upload a video</span></label>
                                <input class="ww-file" id="ww-vrec" type="file" accept="video/*" capture="user" tabindex="-1">
                                <input class="ww-file" id="ww-vup" type="file" accept="video/*" tabindex="-1">
                            </div>
                            <div class="ww-vstat" id="wwVstat" aria-live="polite"></div>
                        </div>
                        <div class="ww-prog" id="wwProg"><i></i></div>
                    </div>
                    <div class="ww-field full"><label for="ww-rate"><span data-i18n="ww.f.rate">Your rate per video</span> <span class="ww-opt">(<span data-i18n="ww.f.optional">optional</span>)</span></label><input id="ww-rate" name="rate" type="text" autocomplete="off"></div>
                    <div class="ww-field full"><label for="ww-note"><span data-i18n="ww.f.note">Anything else you want us to know?</span> <span class="ww-opt">(<span data-i18n="ww.f.optional">optional</span>)</span></label><textarea id="ww-note" name="note"></textarea></div>
                    <input class="ww-hp" type="text" name="website" tabindex="-1" autocomplete="off" aria-hidden="true">
                    <label class="ww-consent"><input type="checkbox" id="ww-consent" required><span><span data-i18n="ww.consent">I agree that Kinedu may store this information and contact me about collaborating.</span> <a href="/privacy" data-i18n="ww.privacy" data-i18n-href="footer.privacyUrl" target="_blank" rel="noopener">Privacy Policy</a></span></label>
                    <div class="ww-err" id="wwErr" role="alert"></div>
                    <div class="ww-submit"><button type="submit" class="ww-btn" id="wwBtn"><span data-i18n="ww.submit">Send my info</span></button></div>
                </div>
            </form>
            <div class="ww-ok" id="wwOk" role="status" tabindex="-1">
                <div class="ww-ico">&#10003;</div>
                <h2 data-i18n="ww.ok.title">Thank you! We got your info.</h2>
                <p data-i18n="ww.ok.body">If a project fits your profile, our partnerships team will write to the email you shared.</p>
            </div>
            <!-- textos que usa el script (los traduce el mismo sistema i18n) -->
            <span class="ww-msg" id="wwMsgRequired" data-i18n="ww.err.required">Please complete the required fields and accept the consent.</span>
            <span class="ww-msg" id="wwMsgDate" data-i18n="ww.err.date">Check the date: use your baby’s birth date or due date.</span>
            <span class="ww-msg" id="wwMsgVideo" data-i18n="ww.err.video">Record or upload your test video.</span>
            <span class="ww-msg" id="wwMsgLong" data-i18n="ww.err.long">Your video is longer than 60 seconds. Please record a shorter one.</span>
            <span class="ww-msg" id="wwMsgBig" data-i18n="ww.err.big">This file is too large. Please record a shorter video.</span>
            <span class="ww-msg" id="wwMsgUpload" data-i18n="ww.err.upload">We could not upload your video. Check your connection and try again.</span>
            <span class="ww-msg" id="wwMsgSend" data-i18n="ww.err.send">We could not send it. Please try again in a moment.</span>
            <span class="ww-msg" id="wwMsgSending" data-i18n="ww.sending">Sending…</span>
            <span class="ww-msg" id="wwMsgUploading" data-i18n="ww.uploading">Uploading your video…</span>
            <span class="ww-msg" id="wwMsgReady" data-i18n="ww.video.ready">Video ready:</span>
        </section>
    </main>

    <script src="/translations.js?v=%(v)s" defer></script>
    <script src="/script.js?v=0851a" defer></script>
    <script>
    (function () {
      var form = document.getElementById('wwForm'), err = document.getElementById('wwErr'), btn = document.getElementById('wwBtn');
      function $(id) { return document.getElementById(id); }
      function txt(id) { return $(id).textContent; }
      function track(label) { try { navigator.sendBeacon('/api/track', JSON.stringify({ page: location.pathname, lang: document.documentElement.lang || 'en', event: 'conversion', cta: label })); } catch (e) {} }
      function showErr(msg) { err.textContent = msg; err.style.display = 'block'; try { err.scrollIntoView({ behavior: 'smooth', block: 'center' }); } catch (e) {} }
      function hideErr() { err.style.display = 'none'; }

      /* Fecha del bebé: hasta 7 años atrás (nacido) y 10 meses adelante (fecha de parto). */
      function iso(d) { return d.getFullYear() + '-' + ('0' + (d.getMonth() + 1)).slice(-2) + '-' + ('0' + d.getDate()).slice(-2); }
      var now = new Date(), birth = $('ww-birth');
      birth.min = iso(new Date(now.getFullYear() - 7, now.getMonth(), now.getDate()));
      birth.max = iso(new Date(now.getFullYear(), now.getMonth() + 10, now.getDate()));

      /* Bloques que aparecen según lo que marque. */
      function sync() {
        $('wwCreator').classList.toggle('ww-hide', !$('ww-int-post').checked);
        var st = form.querySelector('input[name=style]:checked');
        $('wwLinkBox').classList.toggle('ww-hide', !st || st.value !== 'link');
        $('wwVideoBox').classList.toggle('ww-hide', !st || st.value !== 'video');
      }
      form.addEventListener('change', sync); sync();

      /* Video de prueba: máximo 60 s (con 2 s de margen) y 500 MB. */
      var video = null, MAX_SEC = 62, MAX_BYTES = 500 * 1024 * 1024;
      function mmss(s) { s = Math.round(s); return Math.floor(s / 60) + ':' + ('0' + (s %% 60)).slice(-2); }
      function renderVideo() {
        var st = $('wwVstat');
        if (!video) { st.style.display = 'none'; st.textContent = ''; return; }
        st.textContent = '\u2713 ' + txt('wwMsgReady') + ' ' + video.file.name + (video.secs ? ' \u00b7 ' + mmss(video.secs) : '');
        st.style.display = 'block';
      }
      function pick(e) {
        var file = e.target.files && e.target.files[0];
        if (!file) return;
        hideErr();
        if (file.size > MAX_BYTES) { video = null; renderVideo(); e.target.value = ''; return showErr(txt('wwMsgBig')); }
        var v = document.createElement('video'), url = URL.createObjectURL(file), done = false;
        function finish(secs) {
          if (done) return; done = true;
          try { URL.revokeObjectURL(url); } catch (x) {}
          if (secs && isFinite(secs) && secs > MAX_SEC) { video = null; renderVideo(); e.target.value = ''; return showErr(txt('wwMsgLong')); }
          video = { file: file, secs: secs && isFinite(secs) ? secs : 0, id: '' };
          renderVideo();
        }
        v.preload = 'metadata'; v.muted = true;
        v.onloadedmetadata = function () { finish(v.duration); };
        v.onerror = function () { finish(0); };
        setTimeout(function () { finish(0); }, 5000);
        v.src = url;
      }
      $('ww-vrec').addEventListener('change', pick);
      $('ww-vup').addEventListener('change', pick);

      function post(url, body) {
        var ctrl = window.AbortController ? new AbortController() : null;
        var timer = setTimeout(function () { if (ctrl) ctrl.abort(); }, 30000);
        return fetch(url, { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(body), signal: ctrl ? ctrl.signal : undefined })
          .then(function (r) { clearTimeout(timer); return r.json().catch(function () { return null; }).then(function (d) { return { status: r.status, ok: r.ok && !!d && d.ok === true, data: d || {} }; }); },
                function () { clearTimeout(timer); return { status: 0, ok: false, data: {} }; });
      }
      /* Sube el archivo directo a Drive (link de subida que da la API) con barra de avance. */
      function put(uploadUrl, file) {
        return new Promise(function (resolve, reject) {
          var xhr = new XMLHttpRequest(), bar = $('wwProg'), fill = bar.querySelector('i');
          bar.style.display = 'block'; fill.style.width = '0';
          xhr.open('PUT', uploadUrl);
          xhr.upload.onprogress = function (ev) {
            if (!ev.lengthComputable) return;
            var pct = Math.round(ev.loaded / ev.total * 100);
            fill.style.width = pct + '%%';
            btn.textContent = txt('wwMsgUploading') + ' ' + pct + '%%';
          };
          xhr.onload = function () {
            var id = '';
            try { id = JSON.parse(xhr.responseText).id || ''; } catch (x) {}
            if (xhr.status >= 200 && xhr.status < 300 && id) resolve(id); else reject('upload');
          };
          xhr.onerror = function () { reject('upload'); };
          xhr.send(file);
        });
      }

      form.addEventListener('submit', function (e) {
        e.preventDefault();
        hideErr();
        var f = form.elements;
        var name = f.name.value.trim(), email = f.email.value.trim(), country = f.country.value.trim();
        function checked(n) { return Array.prototype.filter.call(form.querySelectorAll('input[name=' + n + ']'), function (c) { return c.checked; }).map(function (c) { return c.value; }); }
        var langs = checked('langs'), interests = checked('interests'), styleSel = checked('style')[0] || '';
        var wantsPost = interests.indexOf('post') >= 0;
        var okMail = /^[^\\s@]+@[^\\s@]+\\.[^\\s@]+$/.test(email);
        if (!name || !okMail || !country || !birth.value || !interests.length || !styleSel || !$('ww-consent').checked ||
            (wantsPost && (!f.platform.value || !f.handle.value.trim() || !f.audience.value)) ||
            (styleSel === 'link' && !f.styleLink.value.trim())) {
          return showErr(txt('wwMsgRequired'));
        }
        if (birth.value < birth.min || birth.value > birth.max) return showErr(txt('wwMsgDate'));
        if (styleSel === 'video' && !video) return showErr(txt('wwMsgVideo'));

        var lang = document.documentElement.lang || 'en';
        var data = { name: name, email: email, country: country, birth: birth.value, langs: langs, interests: interests,
          platform: wantsPost ? f.platform.value : '', handle: wantsPost ? f.handle.value.trim() : '', audience: wantsPost ? f.audience.value : '',
          style: styleSel, styleLink: styleSel === 'link' ? f.styleLink.value.trim() : '', videoId: '',
          rate: f.rate.value.trim(), note: f.note.value.trim(), consent: true, website: f.website.value, lang: lang, page: location.href };
        var label = btn.innerHTML;
        btn.disabled = true; btn.textContent = txt('wwMsgSending');
        function fail(msg, why) { btn.disabled = false; btn.innerHTML = label; $('wwProg').style.display = 'none'; showErr(msg); track('Work with us: ' + why); }

        var step = Promise.resolve('');
        if (styleSel === 'video') {
          step = video.id ? Promise.resolve(video.id) :
            post('/api/work-with-us', { action: 'video', name: name, email: email, fileName: video.file.name, mime: video.file.type || '', size: video.file.size, website: data.website })
              .then(function (r) { if (!r.ok || !r.data.uploadUrl) throw 'upload'; return put(r.data.uploadUrl, video.file); })
              .then(function (id) { video.id = id; return id; });
        }
        step.then(function (videoId) {
          data.videoId = videoId;
          btn.textContent = txt('wwMsgSending');
          return post('/api/work-with-us', data);
        }).then(function (r) {
          if (r.ok) {
            track('Work with us: sent' + (styleSel === 'video' ? ' (video)' : ''));
            /* El formulario se queda en su lugar (bloqueado) y el "gracias" sale donde estaba el botón:
               si se esconde, la página se encoge, brinca y parece que no se envió. */
            form.classList.add('ww-sent');
            Array.prototype.forEach.call(form.elements, function (el) { el.disabled = true; });
            btn.style.display = 'none'; $('wwProg').style.display = 'none';
            var ok = $('wwOk'); ok.style.display = 'block';
            try { ok.focus({ preventScroll: true }); ok.scrollIntoView({ behavior: 'smooth', block: 'center' }); } catch (e2) {}
            return;
          }
          if (r.status === 400) return fail(txt('wwMsgRequired'), 'invalid');
          fail(txt('wwMsgSend'), 'send failed');
        }).catch(function (x) {
          if (x === 'upload') fail(txt('wwMsgUpload'), 'upload failed'); else fail(txt('wwMsgSend'), 'send failed');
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
