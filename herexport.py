#!/usr/bin/env python3
"""Exporteer Catraxx .mdb databases naar JSON + herschaalde albumhoezen."""
import subprocess, json, os, io, base64, re
from PIL import Image

MDB_BIN = "/tmp/mdb/root/usr/bin"
os.environ["LD_LIBRARY_PATH"] = "/tmp/mdb/root/usr/lib/x86_64-linux-gnu"
SRC = "/sessions/quirky-great-mendel/mnt/Catraxx & Muziekverzameling"
OUT = "/sessions/quirky-great-mendel/mnt/outputs/site"

DBS = {
    "cds":      {"file": "Cd's.mdb",                "label": "CD"},
    "vinyl":    {"file": "Vinyl.mdb",               "label": "Vinyl"},
    "zappa":    {"file": "Frank Zappa.mdb",         "label": "Zappa"},
    "bootlegs": {"file": "Frank Zappa Bootlegs.mdb","label": "Zappa Bootleg"},
}

COVER_MAX = 500
JPEG_Q = 82

def mdb_json(path, table):
    r = subprocess.run([f"{MDB_BIN}/mdb-json", path, table], capture_output=True)
    rows = []
    for line in r.stdout.split(b"\n"):
        line = line.strip()
        if not line:
            continue
        try:
            rows.append(json.loads(line))
        except Exception:
            pass
    return rows

def lookup(path, table, key, val):
    d = {}
    for row in mdb_json(path, table):
        if key in row and val in row and row.get(val) not in (None, ""):
            d[str(row[key])] = row[val]
    return d

def clean(s):
    return "" if s is None else str(s).strip()

def year_of(released):
    if not released:
        return ""
    m = re.match(r"(\d{4})", str(released))
    return m.group(1) if m else ""

def save_cover(b64, out_path):
    try:
        raw = base64.b64decode(b64)
        im = Image.open(io.BytesIO(raw)).convert("RGB")
        w, h = im.size
        scale = COVER_MAX / max(w, h)
        if scale < 1:
            im = im.resize((max(1,int(w*scale)), max(1,int(h*scale))), Image.LANCZOS)
        im.save(out_path, "JPEG", quality=JPEG_Q, optimize=True)
        return True
    except Exception:
        return False

def main():
    os.makedirs(OUT, exist_ok=True)
    manifest = {}
    import sys as _sys
    only = _sys.argv[1] if len(_sys.argv)>1 else None
    for coll, meta in DBS.items():
        if only and coll != only:
            continue
        path = os.path.join(SRC, meta["file"])
        print(f"=== {coll} ({meta['file']}) ===", flush=True)
        cover_dir = os.path.join(OUT, "covers", coll)
        os.makedirs(cover_dir, exist_ok=True)

        L_format  = lookup(path, "Format", "FormatID", "Format")
        L_label   = lookup(path, "Label", "LabelID", "Label")
        L_country = lookup(path, "Country", "CountryID", "Country")
        L_genre = {}
        for row in mdb_json(path, "Genre"):
            gid = str(row.get("GenreID",""))
            mg = clean(row.get("MainGenre")); sg = clean(row.get("SubGenre"))
            if mg:
                L_genre[gid] = mg + (f" / {sg}" if sg else "")

        L_artist = lookup(path, "ArtistPerson", "ArtistPersonID", "Name")
        # alle gelinkte artiesten per album, in databasevolgorde
        linked = {}
        for row in mdb_json(path, "ArtistAlbumLink"):
            aid = str(row.get("AlbumID","")); pid = str(row.get("ArtistPersonID",""))
            nm = L_artist.get(pid)
            if not nm:
                continue
            linked.setdefault(aid, [])
            if nm not in linked[aid]:
                linked[aid].append(nm)

        cover_by_album = {}
        for row in mdb_json(path, "AlbumImage"):
            aid = str(row.get("AlbumID","")); idx = row.get("Index", 99)
            img = row.get("Image")
            if isinstance(img, dict) and "$binary" in img:
                cur = cover_by_album.get(aid)
                if cur is None or idx < cur[0]:
                    cover_by_album[aid] = (idx, img["$binary"])

        records = []; ncov = 0
        for a in mdb_json(path, "Album"):
            aid = str(a.get("AlbumID","")); title = clean(a.get("Title"))
            if not title:
                continue
            names = linked.get(aid, [])
            sort_name = clean(a.get("ArtistSort"))
            if len(names) >= 2:
                artist = " & ".join(names)
            elif len(names) == 1:
                # gebruik losse naam als ArtistSort verdacht plakt (kleine->hoofdletter zonder scheiding)
                import re as _re
                if _re.search(r"[a-z][A-Z]", sort_name):
                    artist = names[0]
                else:
                    artist = sort_name or names[0]
            else:
                artist = sort_name
            rec = {
                "id": aid, "a": artist, "t": title,
                "y": year_of(a.get("Released")),
                "fmt": L_format.get(str(a.get("FormatID","")), ""),
                "lbl": L_label.get(str(a.get("LabelID","")), ""),
                "cat": clean(a.get("CatalogNumber")),
                "cty": L_country.get(str(a.get("CountryID","")), ""),
                "gen": L_genre.get(str(a.get("PrimaryGenreID","")), ""),
            }
            if aid in cover_by_album:
                cp = os.path.join(cover_dir, f"{aid}.jpg")
                if os.path.exists(cp) and os.path.getsize(cp) > 0:
                    rec["img"] = 1; ncov += 1
                elif save_cover(cover_by_album[aid][1], cp):
                    rec["img"] = 1; ncov += 1
            records.append(rec)

        records.sort(key=lambda r: (r["a"].lower(), r["t"].lower()))
        with open(os.path.join(OUT, f"data-{coll}.json"), "w", encoding="utf-8") as f:
            json.dump(records, f, ensure_ascii=False, separators=(",",":"))
        manifest[coll] = {"label": meta["label"], "count": len(records), "covers": ncov}
        print(f"  albums: {len(records)}, covers: {ncov}", flush=True)

    mpath = os.path.join(OUT, "manifest.json")
    existing = {}
    if os.path.exists(mpath):
        try: existing = json.load(open(mpath))
        except Exception: existing = {}
    existing.update(manifest)
    with open(mpath, "w", encoding="utf-8") as f:
        json.dump(existing, f, ensure_ascii=False, indent=2)
    print("MANIFEST:", json.dumps(manifest))

if __name__ == "__main__":
    main()
