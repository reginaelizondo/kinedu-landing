#!/usr/bin/env python3
"""Agrega "Work with us" en todo el sitio (dic-2026):
  1. En el menú Team, arriba de Founder.
  2. En el footer, debajo de Privacy Policy, como botón naranja.

Recorre los .html versionados (git ls-files). Es idempotente: un archivo que ya
trae el link no se vuelve a tocar. El idioma del texto y del link sale de la
carpeta (es/, pt/ o raíz). Uso:  python3 scripts/nav/add_work_with_us.py [--dry]
"""
import os, re, subprocess, sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
DRY = "--dry" in sys.argv
LABEL = {"en": "Work with us", "es": "Trabaja con nosotros", "pt": "Trabalhe conosco"}
URL = {"en": "/work-with-us", "es": "/work-with-us?lang=es", "pt": "/work-with-us?lang=pt"}
BTN = ("display:inline-block;width:auto;margin-top:12px;padding:9px 18px;border-radius:999px;"
       "background:#E57339;color:#fff;font-weight:700;text-decoration:none;opacity:1")
PILL = ("display:inline-block;margin-left:4px;padding:4px 12px;border-radius:999px;"
        "background:#E57339;color:#fff;font-weight:700;text-decoration:none")

NAV = re.compile(r'^([ \t]*)(<a href="/founder" class="nd-item" role="menuitem"><span data-i18n="nav\.founder">)', re.M)
# footer de la landing (con i18n), footer del blog (texto fijo) y footer mínimo de categorías
F_I18N = re.compile(r'^([ \t]*)(<a href="(?:/es|/pt)?/privacy" data-i18n="footer\.privacyPolicy" data-i18n-href="footer\.privacyUrl">[^<]*</a>)[ \t]*$', re.M)
F_BLOG = re.compile(r'^([ \t]*)(<a href="(?:/es|/pt)?/privacy">(?:Privacy Policy|Política de Privacidad|Política de Privacidade)</a>)[ \t]*$', re.M)
F_MINI = re.compile(r'(<a href="(?:/es|/pt)?/privacy">Privacy</a>)(</footer>)')

files = subprocess.run(["git", "ls-files", "-z", "*.html"], cwd=ROOT, capture_output=True, check=True).stdout.decode().split("\0")
stats = dict(nav=0, footer_i18n=0, footer_blog=0, footer_mini=0, files=0, skipped=0)
for rel in filter(None, files):
    fp = os.path.join(ROOT, rel)
    if not os.path.isfile(fp): continue
    s = open(fp, encoding="utf-8", errors="surrogateescape").read()
    if "/work-with-us" in s and rel != "work-with-us.html": stats["skipped"] += 1; continue
    lang = "es" if rel.startswith("es/") else "pt" if rel.startswith("pt/") else "en"
    o = s
    if 'data-i18n="nav.workWithUs"' not in s:
        s, n = NAV.subn(lambda m: '%s<a href="%s" class="nd-item" role="menuitem" data-i18n-href="nav.workWithUsUrl"><span data-i18n="nav.workWithUs">%s</span></a>\n%s%s'
                        % (m.group(1), URL[lang], LABEL[lang], m.group(1), m.group(2)), s)
        stats["nav"] += n
    if "footer-wwu" not in s:
        s, n = F_I18N.subn(lambda m: '%s%s\n%s<a href="%s" class="footer-wwu" data-i18n="footer.workWithUs" data-i18n-href="nav.workWithUsUrl" style="%s">%s</a>'
                           % (m.group(1), m.group(2), m.group(1), URL[lang], BTN, LABEL[lang]), s)
        stats["footer_i18n"] += n
        s, n = F_BLOG.subn(lambda m: '%s%s\n%s<a href="%s" class="footer-wwu" style="%s">%s</a>'
                           % (m.group(1), m.group(2), m.group(1), URL[lang], BTN, LABEL[lang]), s)
        stats["footer_blog"] += n
        s, n = F_MINI.subn(lambda m: '%s · <a href="%s" class="footer-wwu" style="%s">%s</a>%s'
                           % (m.group(1), URL[lang], PILL, LABEL[lang], m.group(2)), s)
        stats["footer_mini"] += n
    if s != o:
        stats["files"] += 1
        if not DRY: open(fp, "w", encoding="utf-8", errors="surrogateescape").write(s)
print(("DRY " if DRY else "") + str(stats))
