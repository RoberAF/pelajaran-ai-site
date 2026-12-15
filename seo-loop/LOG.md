# Registro del bucle SEO

## 2026-12-15 — puesta en marcha
- Plantilla generalizada: SD (kelas 1-6), campos `jenis` (kelas/topik/rumus/ujian), `label` y `h1`; índice /latihan-soal/ con grupos por familia.
- Backlog sembrado con 44 temas y volumen de Indonesia (rumus luas lingkaran 40.500, rumus pythagoras 33.100, soal tka sd 14.800, matemáticas kelas 4-6 ~10.000).
- Workflow `seo-loop.yml`: valida, fusiona `claude/seo-*` en main, despliega y avisa a IndexNow.

## 2026-12-15 — página nueva
- Tarea: nueva (`rumus`), martes, sin mejora.
- URL: https://pelajaranai.com/rumus-luas-lingkaran/
- Keyword: «rumus luas lingkaran» (volumen ID 40.500).
- Search Console: no disponible (sin herramienta OpenSEO en esta ejecución); se siguió el backlog.
- Validación: `npm run build`, `check_soal.py` y `seo_check.py` OK.
- Problemas: ninguno. Las rutas de enlace interno desde otras páginas no se tocaron (fuera del alcance permitido).
