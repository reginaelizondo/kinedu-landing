#!/usr/bin/env python3
"""Revisión de fotos: junta en hojas de contacto las fotos que hay que MIRAR.

Este script no juzga nada. Solo arma las hojas para que quien lo corre (Marina o una sesión
con una persona) abra cada hoja y mire cada foto contra la lista de banderas rojas de
agente-landing/00-memoria/reglas.md, sección "Fotos". Nació el 23-dic-2026: una foto
sugerente estuvo dos meses de portada de un artículo de cesárea porque se eligió por las
palabras de búsqueda y nadie la miró.

Uso:
  fotos_check.py nuevas             fotos agregadas o cambiadas en main desde la última revisión
  fotos_check.py visto              marca esa revisión como hecha (solo después de mirar todas las hojas)
  fotos_check.py pagina a.html ...  todas las fotos que usan esas páginas (antes de un preview o de publicar)
  fotos_check.py archivos f1 f2 ... fotos sueltas, por ruta del repo o del disco
  fotos_check.py usadas             auditoría: todas las fotos que usa el sitio (lento en el clon de Marina)

Opciones: --desde <commit> (solo "nuevas") · --sin <prefijo> (repetible) · --cols N · --filas N · --celda ANCHOxALTO

Funciona en el clon de Marina, que no trae blog-media ni blog-photos en la carpeta de trabajo:
las fotos que no están en disco se leen de git.
"""
import datetime, hashlib, io, os, re, shutil, subprocess, sys, tempfile, urllib.parse
from collections import OrderedDict, defaultdict

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
os.chdir(ROOT)
CFG = os.path.expanduser("~/.config/kinedu-agent/history")
BASE_OUT = CFG if os.path.isdir(CFG) else os.path.join(tempfile.gettempdir(), "kinedu-fotos")
OUT = os.path.join(BASE_OUT, "fotos")
STATE = os.path.join(BASE_OUT, "fotos-revisadas-hasta.txt")
PEND = os.path.join(BASE_OUT, "fotos-pendiente.txt")
EXTS = ("jpg", "jpeg", "png", "webp", "avif", "gif")       # orden de preferencia entre gemelas
IMG_RE = re.compile(r"\.(jpe?g|png|webp|avif|gif)$", re.I)
SITE = "https://www.kinedu.com"
SKIP_DIRS = {".git", "node_modules", "blog-media", "blog-photos", ".vercel", "_preview"}
AVISO = ("Abre CADA hoja con Read y mira CADA foto, una por una. Las banderas rojas están en "
         'agente-landing/00-memoria/reglas.md, sección "Fotos". En la duda, es bandera roja.')


def git(*args, binary=False, check=True):
    r = subprocess.run(["git", *args], capture_output=True)
    if check and r.returncode != 0:
        raise RuntimeError("git %s: %s" % (" ".join(args[:3]), r.stderr.decode("utf-8", "replace").strip()[:300]))
    return r.stdout if binary else r.stdout.decode("utf-8", "replace")


def opts():
    o = {"cols": 5, "filas": 4, "celda": (320, 240), "sin": [], "desde": None, "args": []}
    a = sys.argv[2:]
    i = 0
    while i < len(a):
        if a[i] in ("--cols", "--filas") and i + 1 < len(a):
            o[a[i][2:]] = max(1, int(a[i + 1])); i += 2
        elif a[i] == "--celda" and i + 1 < len(a):
            w, h = a[i + 1].lower().split("x"); o["celda"] = (int(w), int(h)); i += 2
        elif a[i] == "--sin" and i + 1 < len(a):
            o["sin"].append(a[i + 1].strip("/")); i += 2
        elif a[i] == "--desde" and i + 1 < len(a):
            o["desde"] = a[i + 1]; i += 2
        else:
            o["args"].append(a[i]); i += 1
    return o


# ---------- de dónde salen los bytes de cada foto ----------

def prefetch(shas):
    """En un clon parcial baja de una vez los blobs que falten (si no, git los baja uno por uno)."""
    shas = [s for s in dict.fromkeys(shas) if s]
    if len(shas) < 4:
        return
    try:
        subprocess.run(["git", "-c", "fetch.negotiationAlgorithm=noop", "fetch", "origin", "--no-tags",
                        "--no-write-fetch-head", "--recurse-submodules=no", "--filter=blob:none", "--stdin"],
                       input=("\n".join(shas) + "\n").encode(), capture_output=True, timeout=600)
    except Exception:
        pass


def blob(sha):
    return git("cat-file", "blob", sha, binary=True)


def sha_en(ref, path):
    out = git("ls-tree", ref, "--", path, check=False).strip()
    return out.split()[2] if out else None


def leer(path, ref="HEAD"):
    """Bytes de una foto: del disco si está, si no de git. Devuelve (bytes o None, id de contenido)."""
    if os.path.isfile(path):
        b = open(path, "rb").read()
        return b, hashlib.sha1(b).hexdigest()
    s = sha_en(ref, path)
    if not s:
        return None, None
    try:
        return blob(s), s
    except Exception:
        return None, s


# ---------- qué páginas usan cada foto ----------

ATTR_RE = re.compile(r"""(?:src|href|content|data-src|data-bg|poster)\s*=\s*["']([^"']+?\.(?:jpe?g|png|webp|avif|gif))(?:[?#][^"']*)?["']""", re.I)
SRCSET_RE = re.compile(r"""srcset\s*=\s*["']([^"']+)["']""", re.I)
CSSURL_RE = re.compile(r"""url\(\s*["']?([^"')]+?\.(?:jpe?g|png|webp|avif|gif))""", re.I)


def refs_de(texto, page):
    """Rutas de repo de las imágenes que usa un HTML/CSS/JS. Devuelve (locales, externas)."""
    crudas = ATTR_RE.findall(texto) + CSSURL_RE.findall(texto)
    for ss in SRCSET_RE.findall(texto):
        crudas += [p.strip().split(" ")[0] for p in ss.split(",") if IMG_RE.search(p.strip().split(" ")[0] or "")]
    loc, ext = [], []
    for u in crudas:
        u = u.strip()
        if u.startswith("data:"):
            continue
        if u.startswith(("http://", "https://", "//")):
            m = re.match(r"(?:https?:)?//(?:www\.)?kinedu\.com(/.*)$", u)
            if not m:
                ext.append(u if not u.startswith("//") else "https:" + u)
                continue
            u = m.group(1)
        u = urllib.parse.unquote(u.split("?")[0].split("#")[0])
        p = u[1:] if u.startswith("/") else os.path.normpath(os.path.join(os.path.dirname(page), u))
        if not p.startswith(".."):
            loc.append(p)
    return list(dict.fromkeys(loc)), list(dict.fromkeys(ext))


def paginas_del_sitio(tipos=(".html",)):
    for folder, dirs, files in os.walk("."):
        dirs[:] = [d for d in dirs if d not in SKIP_DIRS]
        for fn in files:
            if fn.endswith(tipos):
                yield os.path.join(folder, fn)[2:]


def quien_usa(paths):
    """{ruta de imagen: [páginas]} para un conjunto de rutas (cuenta también a la gemela jpg/webp)."""
    stems = defaultdict(set)
    for p in paths:
        stems[os.path.splitext(p)[0]].add(p)
    usa = defaultdict(list)
    for page in paginas_del_sitio():
        try:
            t = open(page, encoding="utf-8", errors="ignore").read()
        except Exception:
            continue
        for r in refs_de(t, page)[0]:
            st = os.path.splitext(r)[0]
            if st in stems:
                for p in stems[st]:
                    if page not in usa[p]:
                        usa[p].append(page)
    return usa


def url_pagina(page):
    u = "/" + re.sub(r"(^|/)index\.html$", r"\1", page)
    return SITE + re.sub(r"\.html$", "", u)


# ---------- agrupar y dibujar ----------

def agrupar(items):
    """items: [(path, id de contenido)]. Junta gemelas (misma carpeta y nombre, distinta extensión) y
    luego fotos idénticas. Devuelve [{'path','sha','paths':[...]}]: una entrada por foto distinta."""
    por_stem = OrderedDict()
    for path, sha in items:
        por_stem.setdefault(os.path.splitext(path)[0], []).append((path, sha))
    grupos = OrderedDict()
    for stem, lst in por_stem.items():
        lst.sort(key=lambda x: EXTS.index(x[0].rsplit(".", 1)[-1].lower()) if x[0].rsplit(".", 1)[-1].lower() in EXTS else 99)
        path, sha = lst[0]
        g = grupos.setdefault(sha or path, {"path": path, "sha": sha, "paths": []})
        g["paths"] += [p for p, _ in lst]
    return list(grupos.values())


def hojas(grupos, o, datos=None):
    """Escribe las hojas en OUT y devuelve (lista de hojas, lista de fotos que no se pudieron abrir)."""
    shutil.rmtree(OUT, ignore_errors=True)
    os.makedirs(OUT, exist_ok=True)
    try:
        from PIL import Image, ImageDraw, ImageFont, ImageOps
    except Exception:
        return sueltas(grupos, datos)
    cw, ch = o["celda"]; cols, filas = o["cols"], o["filas"]; por = cols * filas
    try:
        font = ImageFont.load_default(size=max(14, ch // 11))
    except Exception:
        font = ImageFont.load_default()
    rotas, out = [], []
    for h0 in range(0, len(grupos), por):
        lote = grupos[h0:h0 + por]
        fil = (len(lote) + cols - 1) // cols
        sheet = Image.new("RGB", (cols * cw, fil * ch), (236, 236, 236))
        d = ImageDraw.Draw(sheet)
        for i, g in enumerate(lote):
            n = h0 + i + 1
            x, y = (i % cols) * cw, (i // cols) * ch
            try:
                b = datos[g["path"]] if datos and g["path"] in datos else leer(g["path"])[0]
                im = Image.open(io.BytesIO(b))
                if getattr(im, "is_animated", False):
                    g["nota"] = "gif animado: aquí solo se ve el primer cuadro, ábrelo aparte"
                    im.seek(0)
                im = ImageOps.exif_transpose(im).convert("RGBA")
                g["tam"] = "%dx%d" % im.size
                fondo = Image.new("RGBA", im.size, (255, 255, 255, 255))
                im = Image.alpha_composite(fondo, im).convert("RGB")
                im = ImageOps.contain(im, (cw - 6, ch - 6), Image.LANCZOS)   # completa, sin recortar nada
                sheet.paste(im, (x + (cw - im.width) // 2, y + (ch - im.height) // 2))
            except Exception as e:
                rotas.append(g)
                g["nota"] = "NO SE PUDO ABRIR (%s): hay que verla de otra forma" % type(e).__name__
                d.rectangle([x + 3, y + 3, x + cw - 4, y + ch - 4], outline=(200, 0, 0), width=3)
            t = str(n)
            tw = d.textlength(t, font=font)
            d.rectangle([x + 3, y + 3, x + 12 + tw, y + 10 + getattr(font, "size", 14)], fill=(0, 0, 0))
            d.text((x + 7, y + 4), t, fill=(255, 255, 255), font=font)
        f = os.path.join(OUT, "hoja-%02d.jpg" % (len(out) + 1))
        sheet.save(f, quality=86)
        out.append((f, h0 + 1, h0 + len(lote)))
    return out, rotas


def sueltas(grupos, datos):
    """Sin Pillow: deja cada foto suelta (webp/avif a jpg con sips) para abrirlas una por una."""
    out, rotas = [], []
    for n, g in enumerate(grupos, 1):
        b = datos[g["path"]] if datos and g["path"] in datos else leer(g["path"])[0]
        if not b:
            rotas.append(g); g["nota"] = "NO SE PUDO LEER"; continue
        ext = g["path"].rsplit(".", 1)[-1].lower()
        f = os.path.join(OUT, "foto-%03d.%s" % (n, ext))
        open(f, "wb").write(b)
        if ext in ("webp", "avif", "gif"):
            j = f.rsplit(".", 1)[0] + ".jpg"
            if subprocess.run(["sips", "-s", "format", "jpeg", f, "--out", j], capture_output=True).returncode == 0:
                os.remove(f); f = j
        out.append((f, n, n))
    print("(Pillow no está instalado en este Python: las fotos quedaron sueltas, ábrelas una por una)")
    return out, rotas


def reporte(titulo, grupos, hs, rotas, usa=None, commits=None, externas=None):
    cab = [titulo, ""] + ["HOJA %s  (fotos %d a %d)" % h for h in hs]
    det = []
    for n, g in enumerate(grupos, 1):
        ps = g["paths"]
        s = "%d. %s" % (n, g["path"])
        if len(ps) > 1:
            otros = [p for p in ps if p != g["path"]]
            s += "  (misma foto en %d archivos más: %s%s)" % (len(otros), ", ".join(otros[:4]), " ..." if len(otros) > 4 else "")
        if g.get("tam"):
            s += "  [%s]" % g["tam"]
        det.append(s)
        if g.get("nota"):
            det.append("     OJO: " + g["nota"])
        if g["path"].split("/")[0] != "blog-photos":
            det.append("     en vivo: %s/%s" % (SITE, urllib.parse.quote(g["path"])))
        if usa is not None:
            pg = list(dict.fromkeys(p for x in ps for p in usa.get(x, [])))
            det.append("     la usan %d páginas%s" % (len(pg), (": " + ", ".join(url_pagina(p) for p in pg[:6]) + (" ..." if len(pg) > 6 else "")) if pg else " (ninguna la enlaza)"))
        if commits:
            c = next((commits[x] for x in ps if x in commits), None)
            if c:
                det.append("     entró en: " + c)
    pie = []
    if externas:
        pie += ["", "FOTOS DE OTROS SITIOS (no están en el repo; bájalas con curl a %s y míralas igual):" % OUT]
        pie += ["  - " + u for u in externas]
    if rotas:
        pie += ["", "NO SE PUDIERON ABRIR %d: %s" % (len(rotas), ", ".join(g["path"] for g in rotas))]
    pie += ["", AVISO]
    lista = os.path.join(OUT, "hojas.txt")
    open(lista, "w", encoding="utf-8").write("\n".join(cab + [""] + det + pie) + "\n")
    if len(grupos) > 60:       # lote grande: la lista completa queda en el archivo
        print("\n".join(cab + ["", "(%d fotos: la lista con rutas, páginas y commits está en %s)" % (len(grupos), lista)] + pie))
    else:
        print("\n".join(cab + [""] + det + pie))


# ---------- comandos ----------

def cmd_nuevas(o):
    git("fetch", "origin", "main", "--quiet", check=False)
    head = git("rev-parse", "origin/main").strip()
    base = o["desde"] or (open(STATE).read().strip() if os.path.exists(STATE) else "")
    if base and subprocess.run(["git", "cat-file", "-e", base + "^{commit}"], capture_output=True).returncode != 0:
        base = ""
    if not base:    # primera vez: lo de los últimos 3 días
        base = git("rev-list", "-1", "--before=3 days ago", "origin/main").strip() or git("rev-parse", "origin/main~20", check=False).strip()
    raw = git("diff", "--raw", "--no-renames", "--abbrev=40", "--diff-filter=AM", "-z", base, head).split("\0")
    items = []
    for i in range(0, len(raw) - 1, 2):
        meta, path = raw[i].split(), raw[i + 1]
        if len(meta) >= 5 and IMG_RE.search(path) and not any(path.startswith(s + "/") or path == s for s in o["sin"]):
            items.append((path, meta[3]))
    rango = "%s..%s" % (base[:9], head[:9])
    if not items:
        os.makedirs(BASE_OUT, exist_ok=True)
        open(STATE, "w").write(head + "\n")
        if os.path.exists(PEND):
            os.remove(PEND)
        print("SIN FOTOS NUEVAS (%s). Nada que mirar; revisión marcada al día." % rango)
        return
    grupos = agrupar(items)
    prefetch([g["sha"] for g in grupos])
    datos = {}
    for g in grupos:
        try:
            datos[g["path"]] = blob(g["sha"])
        except Exception:
            datos[g["path"]] = None
    commits = {}
    log = git("log", "--name-only", "--format=@@%h|%an|%ad|%s", "--date=format:%d-%b %H:%M", "%s..%s" % (base, head))
    actual = None
    for line in log.splitlines():
        if line.startswith("@@"):
            h, an, ad, s = line[2:].split("|", 3)
            actual = "%s · %s · %s · %s" % (h, an, ad, s[:90])
        elif line.strip() and line not in commits:
            commits[line] = actual
    usa = quien_usa([p for g in grupos for p in g["paths"]])
    hs, rotas = hojas(grupos, o, datos)
    os.makedirs(BASE_OUT, exist_ok=True)
    open(PEND, "w").write(head + "\n")
    reporte("FOTOS POR REVISAR: %d fotos distintas (%d archivos) en %d hojas · cambios %s" % (len(grupos), len(items), len(hs), rango),
            grupos, hs, rotas, usa, commits)
    print('Cuando hayas mirado todas: python3 scripts/agent/fotos_check.py visto')


def cmd_visto(o):
    if not os.path.exists(PEND):
        print("Nada pendiente de marcar."); return
    head = open(PEND).read().strip()
    open(STATE, "w").write(head + "\n")
    os.remove(PEND)
    print("Revisión de fotos marcada como hecha hasta %s (%s)." % (head[:9], datetime.date.today().isoformat()))


def juntar(paths, o, titulo, usa=None, externas=None):
    paths = [p for p in dict.fromkeys(paths) if not any(p.startswith(s + "/") or p == s for s in o["sin"])]
    if not paths and not externas:
        print("SIN FOTOS que mirar."); return
    if not os.path.isdir(os.path.join(ROOT, "blog-media")):      # clon de Marina: bajar de una vez lo que falte
        prefetch([sha_en("HEAD", p) for p in paths if not os.path.isfile(p)])
    items, datos, faltan = [], {}, []
    for p in paths:
        b, cid = leer(p)
        if b is None:
            faltan.append(p); continue
        items.append((p, cid)); datos[p] = b
    grupos = agrupar(items)
    hs, rotas = hojas(grupos, o, datos)
    reporte("%s: %d fotos distintas (%d archivos) en %d hojas" % (titulo, len(grupos), len(items), len(hs)), grupos, hs, rotas, usa, None, externas)
    if faltan:
        print("\nNO EXISTEN en el repo (%d): %s" % (len(faltan), ", ".join(faltan[:20])))


def cmd_pagina(o):
    paths, externas, usa = [], [], defaultdict(list)
    for page in o["args"]:
        if os.path.isfile(page):
            t = open(page, encoding="utf-8", errors="ignore").read()
        else:
            t = git("show", "HEAD:" + page, check=False)
        if not t:
            print("no encontré la página", page); continue
        loc, ext = refs_de(t, page)
        paths += loc; externas += ext
        for p in loc:
            usa[p].append(page)
    juntar(paths, o, "FOTOS DE %d PÁGINA(S)" % len(o["args"]), usa, list(dict.fromkeys(externas)))


def cmd_archivos(o):
    paths = [os.path.relpath(os.path.abspath(p), ROOT) if os.path.isabs(p) and p.startswith(ROOT) else p for p in o["args"]]
    juntar(paths, o, "FOTOS SUELTAS")


def cmd_usadas(o):
    usa, externas = defaultdict(list), []
    for page in paginas_del_sitio((".html", ".css", ".js")):
        try:
            t = open(page, encoding="utf-8", errors="ignore").read()
        except Exception:
            continue
        loc, ext = refs_de(t, page)
        externas += ext
        for p in loc:
            usa[p].append(page)
    # el WordPress viejo dejó la misma foto en varios tamaños (-300x200, -scaled...): se mira la más grande
    norm = lambda p: re.sub(r"(-scaled)?(-e\d{10,})?(-\d+x\d+)?(@2x)?$", "", os.path.splitext(p)[0])
    por = OrderedDict()
    for p in sorted(usa):
        por.setdefault(norm(p), []).append(p)
    elegidas = []
    for k, lst in por.items():
        ex = [p for p in lst if os.path.isfile(p)] or lst
        elegidas.append(max(ex, key=lambda p: os.path.getsize(p) if os.path.isfile(p) else 0))
    juntar(elegidas, o, "FOTOS QUE USA EL SITIO", usa, list(dict.fromkeys(externas)))


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else ""
    fn = {"nuevas": cmd_nuevas, "visto": cmd_visto, "pagina": cmd_pagina, "archivos": cmd_archivos, "usadas": cmd_usadas}.get(cmd)
    if not fn:
        print(__doc__); sys.exit(0 if cmd in ("", "-h", "--help", "help") else 1)
    fn(opts())
