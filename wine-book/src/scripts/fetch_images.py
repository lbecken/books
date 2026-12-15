#!/usr/bin/env python3
"""Politely fetch curated openly licensed Portuguese wine & region photographs
from Wikimedia Commons (1280px standard thumbs, explicit User-Agent, paced 1.5s)
and record full legal attribution in assets/images/credits.json.
"""
import json
import os
import time
import urllib.parse
import urllib.request

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
IMG_DIR = os.path.join(ROOT, "assets", "images")
os.makedirs(IMG_DIR, exist_ok=True)

HEADERS = {"User-Agent": "ReservaWineBook/1.0 (non-commercial gift book; contact: lbecken@github)"}

# Already-curated images in assets/images/
CREDITS = {
    "douro-hillside-terraces.jpg": {
        "title": "Vineyards on the hillside of the Douro Valley - Portugal",
        "author": "bvi4092",
        "license": "CC BY 2.0",
        "source": "Wikimedia Commons",
        "file": "douro-hillside-terraces.jpg",
    },
    "douro-schist-posts.jpg": {
        "title": "Břidlicové viniční kůly (Pinhão) 001",
        "author": "Petr Adam Dohnálek",
        "license": "CC BY-SA 3.0 cz",
        "source": "Wikimedia Commons",
        "file": "douro-schist-posts.jpg",
    },
}

# Targeted Commons searches (local_name -> list of fallback search terms)
TARGETS = {
    "douro-rabelo-boat.jpg": ["Barco Rabelo Douro Porto", "Rabelo boats Porto Gaia"],
    "douro-pinhao-river.jpg": ["Pinhao Douro river vineyards", "Alto Douro Wine Region valley"],
    "douro-superior-valley.jpg": ["Douro Superior vineyards", "Vila Nova de Foz Coa Douro"],
    "douro-tua-confluence.jpg": ["Foz Tua Douro valley", "Tua river Douro"],
    "gaia-port-cellar.jpg": ["Vila Nova de Gaia wine barrels cellar", "Porto wine cellar barrels"],
    "alentejo-cork-montado.jpg": ["Quercus suber Alentejo montado", "Cork oak tree Alentejo Portugal"],
    "alentejo-cork-bark.jpg": ["Quercus suber bark harvest Portugal", "Cork oak bark stripped Portugal"],
    "alentejo-talha-amphora.jpg": ["Talha vinho Alentejo", "Talhas de barro Alentejo wine"],
    "alentejo-monsaraz-plains.jpg": ["Monsaraz Alentejo landscape", "Reguengos de Monsaraz landscape"],
    "alentejo-estremoz-marble.jpg": ["Estremoz Portugal castle hill", "Estremoz marble quarry Portugal"],
    "alentejo-evora-temple.jpg": ["Evora Portugal historic view", "Mosteiro da Cartuxa Evora"],
    "alentejo-beja-plains.jpg": ["Alentejo vineyards landscape Portugal", "Beja Alentejo plains"],
    "setubal-palacio-bacalhoa.jpg": ["Palacio da Bacalhoa Azeitao", "Quinta da Bacalhoa Azeitao"],
    "setubal-arrabida-coast.jpg": ["Serra da Arrabida Portugal coast", "Parque Natural da Arrabida"],
    "setubal-palmela-vineyards.jpg": ["Palmela Castle vineyards Portugal", "Palmela Portugal hill"],
    "grapes-dark-harvest.jpg": ["Touriga Nacional grapes Portugal", "Red wine grapes vineyard Portugal"],
    "oak-barrels-cellar.jpg": ["Wine barrels oak cellar rows", "French oak wine barrels aging"],
    "dao-vineyards.jpg": ["Dao wine region vineyards Portugal", "Serra da Estrela vineyards"],
    "bairrada-vineyards.jpg": ["Bairrada vineyards Portugal", "Vineyards Portugal autumn"],
    "lisboa-vineyards.jpg": ["Torres Vedras vineyards Portugal", "Sintra coast Portugal hills"],
}

ALLOWED_LICENSES = ("cc by", "cc0", "public domain", "cc-by", "pd")


def api_get(params):
    url = "https://commons.wikimedia.org/w/api.php?" + urllib.parse.urlencode(params)
    req = urllib.request.Request(url, headers=HEADERS)
    with urllib.request.urlopen(req, timeout=20) as resp:
        return json.loads(resp.read().decode("utf-8"))


def strip_html(s):
    import re
    return re.sub(r"<[^>]+>", "", s or "").strip()


def find_and_download(local_name, queries):
    dst = os.path.join(IMG_DIR, local_name)
    if os.path.exists(dst) and os.path.getsize(dst) > 15000:
        print(f"SKIP (exists): {local_name}")
        return CREDITS.get(local_name)

    for q in queries:
        time.sleep(3.5)
        try:
            data = api_get({
                "action": "query",
                "format": "json",
                "generator": "search",
                "gsrnamespace": 6,
                "gsrsearch": f"{q} filetype:bitmap",
                "gsrlimit": 8,
                "prop": "imageinfo",
                "iiprop": "url|size|mime|extmetadata",
                "iiurlwidth": 1280,
            })
        except Exception as e:
            print(f"  search err ({q}): {e}")
            continue

        pages = list((data.get("query") or {}).get("pages", {}).values())
        # Prefer landscape high-res JPEG photos with clean CC/PD licenses
        best = None
        for pg in pages:
            infos = pg.get("imageinfo") or []
            if not infos:
                continue
            ii = infos[0]
            mime = ii.get("mime", "")
            w, h = ii.get("width", 0), ii.get("height", 0)
            if mime != "image/jpeg" or w < 900 or h < 550:
                continue
            ratio = w / max(1, h)
            if ratio < 1.05 or ratio > 2.4:
                continue
            meta = ii.get("extmetadata") or {}
            lic = strip_html((meta.get("LicenseShortName") or {}).get("value", ""))
            if not any(k in lic.lower() for k in ALLOWED_LICENSES):
                continue
            artist = strip_html((meta.get("Artist") or {}).get("value", "")) or "Wikimedia Commons contributor"
            title = pg.get("title", "").replace("File:", "").rsplit(".", 1)[0]
            thumb = ii.get("thumburl") or ii.get("url")
            # Score: prefer 1.35-1.75 aspect ratio and decent resolution
            score = -abs(ratio - 1.5) + min(w, 3000) / 10000.0
            if best is None or score > best[0]:
                best = (score, thumb, {
                    "title": title,
                    "author": artist[:90],
                    "license": lic,
                    "source": "Wikimedia Commons",
                    "url": ii.get("descriptionurl", ""),
                    "file": local_name,
                })
        if best:
            _, url, meta_rec = best
            time.sleep(3.5)
            try:
                req = urllib.request.Request(url, headers=HEADERS)
                with urllib.request.urlopen(req, timeout=25) as r:
                    blob = r.read()
                if len(blob) > 15000:
                    with open(dst, "wb") as f:
                        f.write(blob)
                    print(f"OK: {local_name} ({len(blob)//1024} KB) <- {meta_rec['title']} [{meta_rec['license']}]")
                    return meta_rec
            except Exception as e:
                print(f"  download err ({local_name}): {e}")
    print(f"WARN: could not fetch {local_name}")
    return None


def main():
    credits_path = os.path.join(IMG_DIR, "credits.json")
    if os.path.exists(credits_path):
        try:
            CREDITS.update(json.load(open(credits_path, encoding="utf-8")))
        except Exception:
            pass
    for fn, qs in TARGETS.items():
        rec = find_and_download(fn, qs)
        if rec:
            CREDITS[fn] = rec
    with open(credits_path, "w", encoding="utf-8") as f:
        json.dump(CREDITS, f, indent=2, ensure_ascii=False)
    print(f"Saved {len(CREDITS)} photo credits -> {credits_path}")


if __name__ == "__main__":
    main()
