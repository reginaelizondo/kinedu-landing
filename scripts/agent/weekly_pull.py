#!/usr/bin/env python3
"""Recolector semanal del agente de la landing (kinedu.com).

Junta en un solo JSON lo que el analista de los lunes necesita:
  - Search Console (API, cuenta de servicio): últimos 28 días vs los 28 anteriores,
    por fecha, página y consulta (clics, impresiones, CTR, posición).
  - Clarity (Data Export API): últimos 3 días, totales, por URL y por dispositivo.
    Se guarda cada corrida en history/ para acumular histórico (la API no da más de 3 días).
  - /api/stats de kinedu.com: visitas, conversiones, CTAs y A/B (últimos 14 días,
    partidos en semana actual vs anterior).
  - Masterclasses (admin/summary, engagement, affiliates), Web Promos (placement
    landing-kinedu y assessment-*: llegaron → correos → iniciaron → pagadas), Gift
    (gift-api/summary) y Assessment (admin/summary): mismos endpoints que /analytics,
    misma llave (ANALYTICS_PASSWORD == METRICS_KEY).

Secretos: ~/.config/kinedu-agent/.env (CLARITY_TOKEN, ANALYTICS_PASSWORD, GSC_KEY_FILE,
GSC_PROPERTY). Nunca se imprimen ni se escriben en la salida.

Uso:  ~/.config/kinedu-agent/venv/bin/python scripts/agent/weekly_pull.py [--clarity-only]
Salida: ~/.config/kinedu-agent/history/weekly-YYYY-MM-DD.json (o clarity-YYYY-MM-DD.json)
        y la ruta impresa al final.
"""
import os, sys, json, datetime, urllib.parse
import requests

HOME = os.path.expanduser("~")
CFG = os.path.join(HOME, ".config", "kinedu-agent")
HIST = os.path.join(CFG, "history")
os.makedirs(HIST, exist_ok=True)
TODAY = datetime.date.today()
CLARITY_ONLY = "--clarity-only" in sys.argv

env = {}
for line in open(os.path.join(CFG, ".env")):
    if "=" in line and not line.startswith("#"):
        k, v = line.strip().split("=", 1); env[k] = v.strip()
def secret(k):
    v = env.get(k, "")
    return "" if (not v or v.startswith("pega-aqui")) else v

out = {"generated": TODAY.isoformat(), "errors": []}

# ---------------- Clarity ----------------
def clarity():
    tok = secret("CLARITY_TOKEN")
    if not tok:
        out["errors"].append("clarity: sin token"); return
    # La API da 10 llamadas al día y cada corrida usa 3: si hoy YA SE BAJÓ CON ÉXITO se
    # reutiliza (Guardia, Medidor y Analista corren el mismo día). Un día con 429 nunca se
    # cachea, para no servir un resultado vacío el resto del día. --clarity-fresh fuerza.
    NEED = ("totals", "byUrl", "byDevice")
    cached = os.path.join(HIST, f"clarity-{TODAY.isoformat()}.json")
    if os.path.exists(cached) and "--clarity-fresh" not in sys.argv:
        prev = json.load(open(cached))
        if all(k in prev for k in NEED):
            out["clarity"] = prev; out["clarity"]["cached"] = True; return
    base = "https://www.clarity.ms/export-data/api/v1/project-live-insights"
    h = {"Authorization": "Bearer " + tok}
    res = {"days": 3}
    for name, params in (("totals", {"numOfDays": 3}), ("byUrl", {"numOfDays": 3, "dimension1": "URL"}), ("byDevice", {"numOfDays": 3, "dimension1": "Device"})):
        r = requests.get(base, headers=h, params=params, timeout=60)
        if r.status_code != 200:
            out["errors"].append(f"clarity {name}: http {r.status_code}"); continue
        res[name] = r.json()
    out["clarity"] = res
    # Solo se guarda el caché del día cuando las tres llamadas trajeron datos; si hubo 429
    # u otro error, no se escribe, y la próxima corrida del día vuelve a intentar.
    if not all(k in res for k in NEED):
        return
    with open(os.path.join(HIST, f"clarity-{TODAY.isoformat()}.json"), "w") as f:
        json.dump(res, f)

# ---------------- Search Console ----------------
def gsc():
    key = env.get("GSC_KEY_FILE", ""); prop = env.get("GSC_PROPERTY", "https://www.kinedu.com/")
    if not key or not os.path.exists(key):
        out["errors"].append("gsc: sin archivo de llave"); return
    try:
        from google.oauth2 import service_account
        from google.auth.transport.requests import Request
    except ImportError:
        out["errors"].append("gsc: falta google-auth en el venv"); return
    creds = service_account.Credentials.from_service_account_file(key, scopes=["https://www.googleapis.com/auth/webmasters.readonly"])
    creds.refresh(Request())
    url = "https://www.googleapis.com/webmasters/v3/sites/" + urllib.parse.quote(prop, safe="") + "/searchAnalytics/query"
    H = {"Authorization": "Bearer " + creds.token}
    end = TODAY - datetime.timedelta(days=3)          # GSC tarda ~3 días en cerrar datos
    start = end - datetime.timedelta(days=27)
    pend = start - datetime.timedelta(days=1); pstart = pend - datetime.timedelta(days=27)
    def q(s, e, dims, limit=1000, filters=None):
        body = {"startDate": str(s), "endDate": str(e), "dimensions": dims, "rowLimit": limit}
        if filters: body["dimensionFilterGroups"] = [{"filters": filters}]
        r = requests.post(url, headers=H, json=body, timeout=120)
        if r.status_code != 200:
            out["errors"].append(f"gsc {dims}: http {r.status_code}"); return []
        return r.json().get("rows", [])
    def tot(rows):
        c = sum(x["clicks"] for x in rows); i = sum(x["impressions"] for x in rows)
        pos = (sum(x["position"] * x["impressions"] for x in rows) / i) if i else 0
        return {"clicks": c, "impressions": i, "ctr": (c / i * 100) if i else 0, "position": pos}
    cur_d = q(start, end, ["date"]); prev_d = q(pstart, pend, ["date"])
    cur_p = q(start, end, ["page"], 500); prev_p = q(pstart, pend, ["page"], 500)
    cur_q = q(start, end, ["query"], 500); prev_q = q(pstart, pend, ["query"], 500)
    def keyed(rows): return {x["keys"][0]: x for x in rows}
    pp, pq = keyed(prev_p), keyed(prev_q)
    def merge(cur, prev, n=40):
        items = []
        for x in cur:
            k = x["keys"][0]; p = prev.get(k)
            items.append({"key": k, "clicks": x["clicks"], "impressions": x["impressions"], "position": round(x["position"], 1),
                          "prev_clicks": p["clicks"] if p else 0, "prev_position": round(p["position"], 1) if p else None,
                          "delta_clicks": x["clicks"] - (p["clicks"] if p else 0)})
        top = sorted(items, key=lambda z: -z["clicks"])[:n]
        up = sorted(items, key=lambda z: -z["delta_clicks"])[:15]
        down = sorted(items, key=lambda z: z["delta_clicks"])[:15]
        new = [z for z in items if z["prev_clicks"] == 0 and z["clicks"] >= 3][:15]
        return {"top": top, "up": up, "down": down, "new": new}
    # ¿cuánto del tráfico es blog vs resto?
    def split(rows):
        b = sum(x["clicks"] for x in rows if "/blog/" in x["keys"][0]); t = sum(x["clicks"] for x in rows)
        return {"blog_clicks": b, "other_clicks": t - b}
    out["gsc"] = {
        "window": {"current": [str(start), str(end)], "previous": [str(pstart), str(pend)]},
        "current": tot(cur_d), "previous": tot(prev_d),
        "daily": [{"date": x["keys"][0], "clicks": x["clicks"], "impressions": x["impressions"], "position": round(x["position"], 1)} for x in cur_d],
        "pages": merge(cur_p, pp), "queries": merge(cur_q, pq),
        "split": {"current": split(cur_p), "previous": split(prev_p)},
    }

def bing():
    """Bing Webmaster Tools: clics/impresiones (28 d vs 28 d previos) y, si existe, el
    bloque de rendimiento en respuestas de IA. Mismo formato que gsc() para el reporte."""
    key = secret("BING_API_KEY")
    if not key:
        return  # opcional: sin key no es error
    site = env.get("GSC_PROPERTY", "https://www.kinedu.com/")
    def call(method, extra=""):
        u = f"https://ssl.bing.com/webmaster/api.svc/json/{method}?apikey={urllib.parse.quote(key)}&siteUrl={urllib.parse.quote(site)}{extra}"
        try:
            r = requests.get(u, timeout=60)
            if r.status_code != 200:
                out["errors"].append(f"bing {method}: http {r.status_code}"); return None
            return r.json().get("d")
        except Exception as e:
            out["errors"].append(f"bing {method}: {str(e)[:60]}"); return None
    def msdate(x):
        try: return datetime.date(1970,1,1) + datetime.timedelta(days=int(x[x.find("(")+1:x.find(")")].split("+")[0]) / 86400000)
        except Exception: return None
    rows = call("GetRankAndTrafficStats") or []
    daily = sorted(([(msdate(r.get("Date","")), r.get("Clicks",0), r.get("Impressions",0)) for r in rows]), key=lambda z: (z[0] or datetime.date.min))
    daily = [d for d in daily if d[0]]
    def win(days_back_end, length):
        end = TODAY - datetime.timedelta(days=days_back_end); start = end - datetime.timedelta(days=length-1)
        sel = [d for d in daily if start <= d[0] <= end]
        return {"clicks": sum(d[1] for d in sel), "impressions": sum(d[2] for d in sel), "days": len(sel)}
    cur, prev = win(3, 28), win(31, 28)
    out["bing"] = {
        "current": cur, "previous": prev,
        "daily": [{"date": str(d[0]), "clicks": d[1], "impressions": d[2]} for d in daily[-28:]],
        "note": "Bing Webmaster Tools (GetRankAndTrafficStats). 'AI Performance' aún sin API pública; revisar el panel a mano."
    }

# ---------------- /api/stats ----------------
def site_stats():
    pw = secret("ANALYTICS_PASSWORD")
    if not pw:
        out["errors"].append("stats: sin ANALYTICS_PASSWORD en .env"); return
    r = requests.get("https://www.kinedu.com/api/stats", params={"days": 14, "password": pw}, timeout=120)
    if r.status_code != 200:
        out["errors"].append(f"stats: http {r.status_code}"); return
    d = r.json()
    daily = d.get("daily", [])
    def agg(days):
        pv = sum(x.get("pageViews", 0) for x in days); uv = sum(x.get("uniqueVisitors", 0) for x in days); cv = sum(x.get("conversions", 0) for x in days)
        return {"pageViews": pv, "uniqueVisitors": uv, "conversions": cv, "cvr": (cv / uv * 100) if uv else 0}
    # Gift aparte (30-nov-2026, "dale 3"): 39.5% de las vistas eran Gift y hundian el CVR del sitio.
    # Conversiones/vistas por grupo desde convByPage y pages del daily; utm = tabla "fuente|campaña|página".
    is_gift = lambda p: p.split("?")[0].rstrip("/").endswith("/gift") or p.split("?")[0].endswith("/gift.html")
    def split(days):
        g = {"views": 0, "conversions": 0}; r = {"views": 0, "conversions": 0}; gift_by_lang = {}
        for x in days:
            for p, n in (x.get("pages") or {}).items():
                t = g if is_gift(p) else r; t["views"] += n
                if is_gift(p):
                    gl = gift_by_lang.setdefault(p, {"views": 0, "conversions": 0}); gl["views"] += n
            for p, n in (x.get("convByPage") or {}).items():
                t = g if is_gift(p) else r; t["conversions"] += n
                if is_gift(p):
                    gift_by_lang.setdefault(p, {"views": 0, "conversions": 0})["conversions"] += n
        for t in (g, r, *gift_by_lang.values()):
            t["cvrPerView"] = round(t["conversions"] / t["views"] * 100, 2) if t["views"] else 0
        return {"gift": g, "restOfSite": r, "giftByPage": gift_by_lang}
    def utm_table(days):
        acc = {}
        for x in days:
            for k, n in (x.get("utm") or {}).items(): acc[k] = acc.get(k, 0) + n
        rows = []
        for k, n in sorted(acc.items(), key=lambda kv: -kv[1])[:40]:
            src, camp, page = (k.split("|") + ["", "", ""])[:3]
            rows.append({"source": src, "campaign": camp, "page": page, "views": n})
        return rows
    out["site"] = {
        "giftSplit": {"thisWeek": split(daily[-7:]), "prevWeek": split(daily[:-7][-7:])},
        "utmThisWeek": utm_table(daily[-7:]),
        "thisWeek": agg(daily[-7:]), "prevWeek": agg(daily[:-7][-7:]),
        "topPages": d.get("topPages", [])[:25], "topCTAs": d.get("topCTAs", [])[:25], "topReferrers": d.get("topReferrers", [])[:15],
        "abSummary": d.get("abSummary", {}), "source": (d.get("meta") or {}).get("source"),
    }

# ---------------- Masterclasses, Web Promos, Gift, Assessment (misma llave que /analytics) ----------------
def products():
    pw = secret("ANALYTICS_PASSWORD")
    if not pw:
        out["errors"].append("productos: sin ANALYTICS_PASSWORD"); return
    def get(path, **params):
        params["key"] = pw
        r = requests.get("https://www.kinedu.com/" + path, params=params, timeout=120)
        if r.status_code != 200:
            out["errors"].append(f"{path}: http {r.status_code}"); return None
        return r.json()
    mc = get("masterclasses/api/admin/summary", days=14) or {}
    eng = get("masterclasses/api/admin/engagement") or {}
    aff = get("masterclasses/api/admin/affiliates") or {}
    out["masterclasses"] = {
        "days": 14, "funnel": mc.get("funnel"), "people": mc.get("people"), "totals": mc.get("totals"),
        "byDay": mc.get("byDay", []), "byProduct": mc.get("byProduct", []), "byPage": (mc.get("byPage") or [])[:20],
        "byCta": (mc.get("byCta") or [])[:20], "byDestination": mc.get("byDestination", []), "sources": mc.get("sources", []),
        "engagementKpis": eng.get("kpis"), "engagementByClass": (eng.get("byClass") or [])[:15],
        "affiliatesTotals": aff.get("totals"),
    }
    # Embudo de webpromo para el link que usa toda la landing (home, nav, blog): llegaron → correos → iniciaron → pagadas
    wp = {}
    for pid in ("landing-kinedu", "assessment-meta", "assessment-landing"):
        d = get("wp-api/placement", id=pid, days=14)
        if d: wp[pid] = {"placement": d.get("placement"), "stats": d.get("stats")}
    out["webpromo"] = wp
    g = get("gift-api/summary", days=14) or {}
    out["gift"] = {"days": 14, "totals": g.get("totals"), "revenue": g.get("revenue"), "byDay": g.get("byDay", []), "byLang": g.get("byLang"), "bySource": g.get("bySource")}
    a = get("assessment/api/admin/summary") or {}
    out["assessment"] = {"totals": a.get("totals"), "byDay": (a.get("byDay") or [])[-14:], "byTier": a.get("byTier"), "events30d": a.get("events30d")}

clarity()
if not CLARITY_ONLY:
    gsc(); bing(); site_stats(); products()
name = f"clarity-{TODAY.isoformat()}.json" if CLARITY_ONLY else f"weekly-{TODAY.isoformat()}.json"
path = os.path.join(HIST, name)
if not CLARITY_ONLY:
    with open(path, "w") as f: json.dump(out, f, indent=1, ensure_ascii=False)
print("errores:", out["errors"] or "ninguno")
print("salida:", path)
