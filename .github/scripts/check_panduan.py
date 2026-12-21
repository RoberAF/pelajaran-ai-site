#!/usr/bin/env python3
"""Checks a panduan JSON (honest "best apps" guide) before it is published.

Usage: check_panduan.py src/content/panduan/<slug>.json ...
Errors fail the run; warnings are printed only.
"""
import json, re, sys
from datetime import date, datetime
from pathlib import Path

RATING = re.compile(r"(★|⭐|\bbintang\s*[1-5]\b|\b[1-5][.,]\d\s*(/\s*5|dari\s*5)\b|\b[1-5]\s*(bintang|stars?)\b|\bdari\s*5\s*bintang\b|\brating\s*[1-5]([.,]\d)?\b|\b\d+([.,]\d+)?\s*(juta|ribu|rb|k|m)?\s*(ulasan|review)\b)", re.I)
BRAND_IN_TEXT = "Pelajaran AI"

def strings(o):
    if isinstance(o, str): yield o
    elif isinstance(o, list):
        for x in o: yield from strings(x)
    elif isinstance(o, dict):
        for k, v in o.items():
            if k not in ("url",): yield from strings(v)

def check(path: Path):
    errs, warns = [], []
    d = json.loads(path.read_text(encoding="utf-8"))
    if d.get("slug") != path.stem: errs.append(f"slug {d.get('slug')!r} != file name {path.stem!r}")
    if not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", d.get("slug", "")): errs.append("slug must be lowercase-hyphen")
    t, desc = d.get("title", ""), d.get("description", "")
    if len(t) > 65: errs.append(f"title {len(t)} chars (max 65)")
    if not 120 <= len(desc) <= 160: errs.append(f"description {len(desc)} chars (120-160)")
    apps = d.get("aplikasi", [])
    if not 4 <= len(apps) <= 8: errs.append(f"{len(apps)} apps (4-8)")
    mine = [a for a in apps if a.get("milik_kami")]
    if len(mine) != 1: errs.append(f"exactly one app must have milik_kami=true (found {len(mine)})")
    elif mine[0].get("nama") != BRAND_IN_TEXT: errs.append(f"our app must be named {BRAND_IN_TEXT!r}")
    names = [a.get("nama", "").lower() for a in apps]
    if len(set(names)) != len(names): errs.append("duplicate app names")
    for a in apps:
        for k in ("cocok_untuk", "harga", "platform", "ringkasan", "url"):
            if not str(a.get(k, "")).strip(): errs.append(f"{a.get('nama')}: empty {k}")
        if not a.get("kekurangan"): errs.append(f"{a.get('nama')}: needs at least one kekurangan (honesty)")
    try:
        day = datetime.strptime(d.get("diperbarui", ""), "%Y-%m-%d").date()
        if day > date.today(): errs.append("diperbarui is in the future")
    except ValueError:
        errs.append("diperbarui must be YYYY-MM-DD")
    for s in strings({k: v for k, v in d.items() if k != "sumber"}):
        m = RATING.search(s)
        if m: errs.append(f"rating/review count not allowed: {m.group(0)!r}")
    if len(d.get("faq", [])) < 3: errs.append("needs 3+ faq")
    if not d.get("sumber"): errs.append("needs sumber (official pages used)")
    words = sum(len(s.split()) for s in strings(d))
    if words < 900: warns.append(f"only ~{words} words (aim 1200+)")
    return errs, warns

def main():
    bad = 0
    for f in sys.argv[1:]:
        errs, warns = check(Path(f))
        print(("[FAIL] " if errs else "[ok] ") + f)
        for e in errs: print("   error:", e)
        for w in warns: print("   warn: ", w)
        bad += bool(errs)
    print(f"check_panduan: {len(sys.argv) - 1} file(s), {bad} failed")
    sys.exit(1 if bad else 0)

if __name__ == "__main__":
    main()
