#!/usr/bin/env python3
"""Candado de licencias: ninguna foto sin licencia en kinedu.com. Nunca.

Nació el 23-dic-2026. En octubre se dijo "todas las fotos del blog ya son de Envato" y no era
cierto: 158 fotos de stock viejas se habían dado por propias porque el archivo se llamaba
"NNNN-Kinedu-tema.jpg". Nadie las miró. Este script no deja que vuelva a pasar: toda imagen
que el sitio usa tiene que estar en una de dos listas, y si no está, falla.

  1. scripts/imagenes/registro-covers.csv   portadas de Envato (suscripción de Kinedu).
  2. scripts/imagenes/fotos-permitidas.csv  todo lo demás, una línea por imagen:
       propia     sesión de fotos, cuadro de video, captura de la app o ilustración de Kinedu
       sitio      imagen de diseño del sitio (retratos de expertas, logos, tarjetas og)
       libro      portada de un libro que el artículo reseña
       externa    imagen servida desde otro dominio (URL exacta)
       envato     foto de Envato (cuenta de Kinedu) que vive fuera de covers/; la nota trae el
                  código de licencia y el PDF está en Drive (licencias Envato/)
       pendiente  DEUDA: está en el sitio pero falta su certificado. Esta lista solo se achica.

Una imagen se agrega a fotos-permitidas.csv solo después de ABRIRLA Y MIRARLA (nunca por el
nombre del archivo) y de saber de dónde salió. Si es de stock, no va aquí: se baja de Envato
con la cuenta de Kinedu, se guarda su certificado y entra por reemplazar_covers.py.

Uso:
  python3 scripts/imagenes/auditar_licencias.py           audita todo el sitio; sale con 1 si algo falla
  python3 scripts/imagenes/auditar_licencias.py --deuda   además lista la deuda (pendientes y portadas sin certificado)

Corre solo antes de cada commit (scripts/hooks/pre-commit) y todos los días con la Guardia.
Funciona en el clon de Marina, que no trae blog-media en la carpeta de trabajo.
"""
import csv, os, re, subprocess, sys, urllib.parse
from collections import defaultdict

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
os.chdir(ROOT)
DIR = "scripts/imagenes"
SKIP = {".git", "node_modules", "blog-media", "blog-photos", ".vercel", ".claude", "_preview"}
EXT = r"(?:jpe?g|png|webp|gif|avif)"
IMG = re.compile(
    r"""(?:https?:)?//[^\s"'()<>,]+?\.%s\b|/[^\s"'()<>,]+?\.%s\b|(?<=["'(=\s,])[A-Za-z0-9_.%%][^\s"'()<>,:]*?\.%s\b"""
    % (EXT, EXT, EXT), re.I)
PROPIOS = {"www.kinedu.com", "kinedu.com"}
TALLA = re.compile(r"-\d+x\d+$")


def stem(path):
    return TALLA.sub("", os.path.splitext(path)[0])


def cargar():
    reg = set()
    with open(os.path.join(DIR, "registro-covers.csv"), encoding="utf-8") as f:
        for r in csv.DictReader(f):
            reg.add(os.path.splitext(os.path.basename(r["cover_nueva"]))[0])
    perm = {}
    with open(os.path.join(DIR, "fotos-permitidas.csv"), encoding="utf-8") as f:
        for r in csv.DictReader(f):
            perm[r["clave"]] = r["tipo"]
    sin_cert = set()
    p = os.path.join(DIR, "covers-sin-certificado.csv")
    if os.path.exists(p):
        with open(p, encoding="utf-8") as f:
            sin_cert = {r["cover"] for r in csv.DictReader(f)}
    return reg, perm, sin_cert


def cover_ok(nombre, reg):
    # "<nombre>-v2" registrado: <nombre> es la copia que se dejó para quien trae la vieja en caché.
    return nombre in reg or nombre + "-v2" in reg


def juzgar(path, reg, perm):
    """path del repo de una imagen. Devuelve None si está permitida, o el motivo si no."""
    if path.startswith("blog-media/covers/"):
        n = os.path.splitext(os.path.basename(path))[0]
        return None if cover_ok(n, reg) else "portada que no está en registro-covers.csv"
    if path.startswith("blog-media/"):
        return None if stem(path) in perm else "imagen del blog que no está en fotos-permitidas.csv"
    return None if path in perm else "imagen del sitio que no está en fotos-permitidas.csv"


def main():
    reg, perm, sin_cert = cargar()
    fallas = defaultdict(set)          # (motivo, imagen) -> páginas
    usadas = set()
    paginas = 0
    for dp, dn, fn in os.walk("."):
        dn[:] = [d for d in dn if d not in SKIP]
        for f in fn:
            if not f.endswith((".html", ".xml")):
                continue
            rel = os.path.relpath(os.path.join(dp, f), ".")
            paginas += 1
            with open(rel, encoding="utf-8", errors="ignore") as fh:
                t = fh.read()
            for u in set(IMG.findall(t)):
                u = u.replace("&amp;", "&")
                if u.startswith("//"):
                    u = "https:" + u
                if u.startswith("http"):
                    pr = urllib.parse.urlparse(u)
                    if pr.netloc.lower() not in PROPIOS:
                        if perm.get(u) != "externa":
                            fallas[("imagen de otro dominio que no está en fotos-permitidas.csv", u)].add(rel)
                        continue
                    p = pr.path
                else:
                    p = u
                p = urllib.parse.unquote(p.split("?")[0])
                if not p.startswith("/"):
                    p = os.path.normpath(os.path.join("/" + os.path.dirname(rel), p))
                p = p.lstrip("/")
                if not p.startswith("blog-media/") and not os.path.isfile(p):
                    continue           # enlace a un archivo que no existe: no es una foto publicada
                usadas.add(p)
                motivo = juzgar(p, reg, perm)
                if motivo:
                    fallas[(motivo, p)].add(rel)

    # Archivos publicados en blog-media aunque ninguna página los use: también son públicos.
    if os.path.isdir("blog-media"):
        en_disco = [os.path.join(dp, f) for dp, _, fn in os.walk("blog-media") for f in fn]
    else:
        en_disco = subprocess.run(["git", "ls-files", "blog-media"], capture_output=True, text=True).stdout.split("\n")
    for p in en_disco:
        if re.search(r"\.%s$" % EXT, p, re.I):
            motivo = juzgar(p, reg, perm)
            if motivo:
                fallas[(motivo + " (archivo publicado)", p)].add("-")

    pendientes = sorted(k for k, t in perm.items() if t == "pendiente")
    print("Licencias de fotos: %d páginas, %d imágenes en uso." % (paginas, len(usadas)))
    print("Deuda: %d imágenes 'pendiente' y %d portadas de Envato sin certificado guardado."
          % (len(pendientes), len(sin_cert)))
    if "--deuda" in sys.argv:
        for k in pendientes:
            print("  pendiente  " + k)
        for k in sorted(sin_cert):
            print("  sin certificado  blog-media/covers/" + k)
    if not fallas:
        print("OK: toda imagen del sitio está en el registro de Envato o en la lista de permitidas.")
        return 0
    print("\nFALLA: %d imágenes sin licencia registrada. No se publica así." % len(fallas))
    for (motivo, img), pags in sorted(fallas.items()):
        pags = sorted(pags)
        print("  - %s\n      %s\n      en: %s%s" % (img, motivo, ", ".join(pags[:3]),
              " y %d más" % (len(pags) - 3) if len(pags) > 3 else ""))
    print("\nQué hacer: si es foto de stock, se baja de Envato con la cuenta de Kinedu, se guarda el\n"
          "certificado y entra con scripts/imagenes/reemplazar_covers.py. Si es propia de Kinedu, se\n"
          "abre, se mira y se agrega a scripts/imagenes/fotos-permitidas.csv. Con duda, se le pregunta a Paola.")
    return 1


if __name__ == "__main__":
    sys.exit(main())
