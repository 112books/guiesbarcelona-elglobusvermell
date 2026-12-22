#!/usr/bin/env python3
"""Fetch GoatCounter stats and write admin-intern/stats/analytics.json.

Executat per GitHub Actions (goatcounter.yml) amb les variables d'entorn:
  GC_TOKEN  → token API de GoatCounter (GitHub Secret)
  GC_SITE   → nom del compte (ex: guiesbarcelona)
  DAYS      → dies a incloure (per defecte: 365)

Comportament en cas d'error:
  - Si GC_TOKEN / GC_SITE no estan configurats: preserva les dades existents.
  - Si l'API retorna 0 visites: preserva les dades existents.
  - Surt amb codi 0 en tots dos casos perquè el workflow no falli.
"""
from __future__ import annotations

import json
import os
import sys
import time
from datetime import datetime, timedelta, timezone

try:
    import requests
except ImportError:
    print("ERROR: cal instal·lar requests: pip install requests", file=sys.stderr)
    sys.exit(1)

GC_TOKEN = os.environ.get("GC_TOKEN", "")
GC_SITE  = os.environ.get("GC_SITE", "")
DAYS     = int(os.environ.get("DAYS", "365"))
OUT_PATH = "admin-intern/stats/analytics.json"


def existing_total() -> int:
    """Retorna el total de visites de l'analytics.json actual, o 0 si no existeix."""
    try:
        with open(OUT_PATH) as f:
            return json.load(f).get("total", 0)
    except Exception:
        return 0


def preserve_existing(reason: str) -> None:
    """No sobreescriu el fitxer existent. Informa i surt."""
    prev = existing_total()
    print(f"WARN: {reason}. Es preserven les dades existents ({prev} visites).", file=sys.stderr)
    sys.exit(0)


if not GC_TOKEN or not GC_SITE:
    preserve_existing("GC_TOKEN o GC_SITE no configurats")

BASE    = f"https://{GC_SITE}.goatcounter.com/api/v0"
HEADERS = {"Authorization": f"Bearer {GC_TOKEN}"}

now   = datetime.now(timezone.utc)
end   = now.strftime("%Y-%m-%d")
start = (now - timedelta(days=DAYS)).strftime("%Y-%m-%d")
# /stats/total NO accepta limit: es la font del total i de la serie diaria.
# /stats/hits mai no retorna mes de 100 pagines.
PARAMS = {"start": start, "end": end}

LANGS = {"ca", "es", "en", "fr", "de", "it", "pt"}


def _gc_get(endpoint: str, params: dict | None = None, retries: int = 3) -> dict:
    url = BASE + endpoint
    for attempt in range(retries):
        try:
            resp = requests.get(url, headers=HEADERS, params=params or PARAMS, timeout=20)
            resp.raise_for_status()
            return resp.json()
        except Exception as exc:
            if attempt < retries - 1:
                time.sleep(2 ** attempt)
            else:
                raise exc
    return {}


def _norm_stats(stats: list) -> list:
    out = []
    for item in stats:
        name  = item.get("name") or item.get("id") or "Desconegut"
        count = item.get("count", 0)
        if count > 0:
            out.append({"name": name, "id": item.get("id", name), "count": count})
    return sorted(out, key=lambda x: x["count"], reverse=True)


def _extract_section(path: str) -> str:
    if not path:
        return "inici"
    parts = [p for p in path.strip("/").split("/") if p]
    if not parts:
        return "inici"
    idx = 1 if parts[0] in LANGS else 0
    return parts[idx] if idx < len(parts) else "inici"


def safe_fetch(endpoint: str) -> list:
    try:
        data = _gc_get(endpoint)
        return _norm_stats(data.get("stats", []))
    except Exception as exc:
        print(f"WARN: {endpoint} fallat: {exc}", file=sys.stderr)
        return []


# ── Hits per pàgina ───────────────────────────────────────────────────────────
try:
    hits_raw = _gc_get("/stats/hits", {**PARAMS, "limit": 100}).get("hits", [])
except Exception as exc:
    preserve_existing(f"hits fetch fallat: {exc}")
    hits_raw = []

# Guard: /stats/hits pot tornar null (o una llista buida) de forma intermitent.
# En aquest cas conservem l'analytics.json existent en lloc d'esborrar-ne el
# detall de pàgines i seccions.
if not hits_raw:
    preserve_existing("/stats/hits ha retornat null o buit")

by_section: dict[str, int] = {}
total = 0
hits_by_day_map: dict[str, int] = {}
hits_pages: dict[str, int] = {}
pages_daily: dict[str, dict[str, int]] = {}
sections_daily: dict[str, dict[str, int]] = {}

for path_item in hits_raw:
    path    = path_item.get("path", "")
    section = _extract_section(path)
    path_total = 0

    for stat in path_item.get("stats", []):
        date  = (stat.get("day") or "")[:10]
        count = stat.get("daily", 0)
        if not count:
            continue
        total += count
        path_total += count
        by_section[section] = by_section.get(section, 0) + count
        if date:
            hits_by_day_map[date] = hits_by_day_map.get(date, 0) + count
            # Desglossament diari per pàgina i per secció: permet filtrar el
            # dashboard per dia / setmana / mes / trimestre / any.
            pages_daily.setdefault(path, {})
            pages_daily[path][date] = pages_daily[path].get(date, 0) + count
            sections_daily.setdefault(section, {})
            sections_daily[section][date] = sections_daily[section].get(date, 0) + count

    if path_total > 0:
        hits_pages[path] = hits_pages.get(path, 0) + path_total

if total == 0:
    preserve_existing("l'API ha retornat 0 visites")

hits_by_day = [{"date": k, "count": v} for k, v in sorted(hits_by_day_map.items())]

# Total i serie diaria reals de /stats/total: /stats/hits nomes retorna les 100
# pagines mes visitades i la seva suma queda curta.
try:
    total_raw = _gc_get("/stats/total", PARAMS)
except Exception as exc:
    print(f"WARN: /stats/total fallat: {exc}", file=sys.stderr)
    total_raw = {}
if total_raw.get("total"):
    total = int(total_raw["total"])
_tdays = {}
for _s in (total_raw.get("stats") or []):
    _d = str(_s.get("day") or "")[:10]
    if len(_d) == 10:
        _tdays[_d] = int(_s.get("daily") or 0)
if _tdays:
    _first = next((d for d, c in sorted(_tdays.items()) if c > 0), None)
    hits_by_day = [
        {"date": d, "count": c} for d, c in sorted(_tdays.items())
        if _first is None or d >= _first
    ]
hits_top    = sorted(
    [{"path": k, "count": v} for k, v in hits_pages.items()],
    key=lambda x: x["count"], reverse=True
)[:30]


def sort_daily(daily_map: dict[str, dict[str, int]]) -> dict[str, dict[str, int]]:
    """Ordena per total desc i, dins de cada clau, les dates ascendentment."""
    return {
        key: dict(sorted(series.items()))
        for key, series in sorted(
            daily_map.items(), key=lambda kv: sum(kv[1].values()), reverse=True
        )
    }

# ── Estadístiques opcionals ───────────────────────────────────────────────────
browsers  = safe_fetch("/stats/browsers")
systems   = safe_fetch("/stats/systems")
sizes     = safe_fetch("/stats/sizes")
locations = safe_fetch("/stats/locations")
refs      = safe_fetch("/stats/toprefs")

# ── Escriu el fitxer ──────────────────────────────────────────────────────────
analytics = {
    "generated":   datetime.now(timezone.utc).isoformat().replace("+00:00", "Z"),
    "period":      {"start": start, "end": end},
    "total":       total,
    "total_unique": 0,
    "hits_by_day": hits_by_day,
    "hits":        hits_top,
    "by_section":  by_section,
    "pages_daily":    sort_daily(pages_daily),
    "sections_daily": sort_daily(sections_daily),
    "by_lang":     {},
    "browsers":    browsers,
    "systems":     systems,
    "sizes":       sizes,
    "locations":   locations,
    "refs":        refs,
}

os.makedirs(os.path.dirname(OUT_PATH), exist_ok=True)
with open(OUT_PATH, "w") as f:
    json.dump(analytics, f, indent=2)

print(
    f"analytics.json generat: {total} visites ({start} → {end}), "
    f"{len(pages_daily)} pàgines i {len(sections_daily)} seccions amb detall diari"
)
