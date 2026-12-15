#!/usr/bin/env python3
"""Content checks for pelajaranai.com page JSON (src/content/halaman/*.json) beyond the Astro schema.

Usage: check_soal.py FILE.json [...]   Exits 1 on any error.
"""
import json, re, sys
from collections import Counter

BAD_OPTS = re.compile(r"\b(semua (jawaban )?benar|semua salah|tidak ada (jawaban )?yang benar|a dan b benar)\b", re.I)
failed = 0
for path in sys.argv[1:]:
    errs, warns = [], []
    try:
        d = json.load(open(path, encoding="utf-8"))
    except Exception as e:  # noqa: BLE001
        print(f"[FAIL] {path}: invalid JSON: {e}"); failed += 1; continue
    slug = d.get("slug", "")
    if not path.endswith(f"/{slug}.json"):
        errs.append(f"slug {slug!r} does not match the file name")
    if not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", slug):
        errs.append("slug must be lowercase words joined by hyphens")
    if len(d.get("title", "")) > 65:
        errs.append(f"title is {len(d['title'])} chars (max 65)")
    if not 120 <= len(d.get("description", "")) <= 160:
        errs.append(f"description is {len(d.get('description', ''))} chars (120-160)")
    blob = json.dumps(d, ensure_ascii=False)
    if re.search(r"pelajaran ?ai", blob, re.I):
        errs.append("mentions Pelajaran AI inside the content (the template adds the app CTA)")
    judul = {b["judul"] for b in d.get("bab", [])}
    soal = d.get("soal", [])
    if not 15 <= len(soal) <= 25:
        errs.append(f"{len(soal)} soal (expected 15-25)")
    seen = set()
    for i, s in enumerate(soal, 1):
        if s.get("bab") not in judul:
            errs.append(f"soal {i}: bab {s.get('bab')!r} is not one of the bab titles")
        opts = s.get("options", [])
        if len({o.strip() for o in opts}) != len(opts):
            errs.append(f"soal {i}: duplicate options")
        if any(BAD_OPTS.search(o) for o in opts):
            errs.append(f"soal {i}: 'semua benar'-style option")
        if not s.get("pembahasan", "").strip():
            errs.append(f"soal {i}: empty pembahasan")
        q = s.get("q", "").strip().lower()
        if q in seen:
            errs.append(f"soal {i}: duplicate question")
        seen.add(q)
    dist = Counter(s.get("answer") for s in soal)
    if soal and max(dist.values()) > 0.45 * len(soal):
        errs.append(f"answer positions too uneven: {dict(sorted(dist.items()))}")
    if len(d.get("faq", [])) < 3:
        warns.append("fewer than 3 FAQ")
    print(f"[{'FAIL' if errs else 'ok'}] {path}")
    for e in errs: print("   error:", e)
    for w in warns: print("   warn: ", w)
    failed += bool(errs)
sys.exit(1 if failed else 0)
