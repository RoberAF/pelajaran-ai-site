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

## 2026-12-16 — página nueva
- Tarea: nueva (`rumus`), miércoles, sin mejora (no es domingo).
- URL: https://pelajaranai.com/rumus-pythagoras/
- Keyword: «rumus pythagoras» (volumen ID 33.100).
- Search Console: usado. Solo 9 filas (marca y home, sin consultas nuevas ni candidatas a mejora); se siguió el backlog.
- Validación: `npm run build`, `check_soal.py` y `seo_check.py` OK.
- Problemas: ninguno.

## 2026-12-17 — bloqueado (sin página)
- Tarea prevista: panduan `aplikasi-belajar-matematika-terbaik` (primer `todo`, keyword «aplikasi belajar matematika», volumen ID 720).
- Search Console: usado. 10 filas (marca y home); sin consultas nuevas ni candidatas a mejora.
- Bloqueo: WebFetch falla con `getaddrinfo ENOTFOUND` para apps.apple.com (ficha de Pelajaran AI) y www.khanacademy.org. Sin acceso a las webs oficiales no se pueden verificar precio, plataformas ni funciones, y el playbook prohíbe escribir lo no comprobado.
- Necesita humano: permitir en la red del entorno de la tarea apps.apple.com, play.google.com y las webs oficiales de las apps a comparar (Khan Academy, Photomath, Duolingo, etc.).
- Validación: no aplica; no se publicó ninguna página. El backlog no se ha modificado.

## 2026-12-18 — bloqueado (sin página)
- Tarea prevista: panduan `aplikasi-belajar-matematika-terbaik` (primer `todo`, keyword «aplikasi belajar matematika», volumen ID 720).
- Search Console: usado. 11 filas (marca y home); sin consultas nuevas ni candidatas a mejora.
- Bloqueo: persiste el del 2026-12-17. WebFetch falla con `getaddrinfo ENOTFOUND` para apps.apple.com; no se pueden verificar los datos de Pelajaran AI ni de las otras apps.
- Necesita humano: permitir en la red del entorno apps.apple.com, play.google.com y las webs oficiales de las apps a comparar (Khan Academy, Photomath, Duolingo, etc.). Alternativa: mover el item panduan al final del backlog para que el bucle siga con páginas `kelas`/`ujian`.
- Validación: no aplica; no se publicó ninguna página. El backlog no se ha modificado.

## 2026-12-19 — página nueva
- Tarea: nueva (`ujian`), sábado, sin mejora. El primer `todo` era panduan `aplikasi-belajar-matematika-terbaik`: WebFetch falla con `ENOTFOUND` (pelajaranai.com, khanacademy.org), por lo que se marcó `blocked` en el backlog y se siguió con el primer `todo` no panduan.
- URL: https://pelajaranai.com/soal-tka-sd/
- Keyword: «soal tka sd» (volumen ID 14.800).
- Search Console: usado. 13 filas (marca y home); sin consultas nuevas ni candidatas a mejora.
- Validación: `npm run build`, `check_soal.py` y `seo_check.py` OK.
- Necesita humano: permitir en la red del entorno los dominios de las webs oficiales (apps.apple.com, khanacademy.org, etc.) para desbloquear los panduan; luego poner el item en `todo`.

## 2026-12-20 — página nueva
- Tarea: nueva (`kelas`), domingo pero sin candidatas a mejora (ninguna página con 300+ impresiones), así que 2a. El panduan sigue `blocked`.
- URL: https://pelajaranai.com/soal-matematika-kelas-4/
- Keyword: «soal matematika kelas 4» (volumen ID 12.100).
- Search Console: usado. 14 filas (marca y home); sin consultas nuevas ni candidatas.
- Validación: `npm run build`, `check_soal.py` y `seo_check.py` OK.
- Problemas: ninguno. Pendiente humano: desbloquear red para los panduan.

## 2026-12-22 — página nueva
- Tarea: nueva (`kelas`), martes, sin mejora. El panduan sigue `blocked`.
- URL: https://pelajaranai.com/soal-matematika-kelas-5/
- Keyword: «soal matematika kelas 5» (volumen ID 9.900).
- Search Console: usado. 14 filas (marca y home); sin consultas nuevas ni candidatas a mejora.
- Validación: `npm run build`, `check_soal.py` y `seo_check.py` OK.
- Problemas: ninguno. Pendiente humano: desbloquear red para los panduan.

## 2026-12-23 — página nueva
- Tarea: nueva (`kelas`), miércoles, sin mejora. El panduan sigue `blocked`.
- URL: https://pelajaranai.com/soal-matematika-kelas-6/
- Keyword: «soal matematika kelas 6» (volumen ID 9.900).
- Search Console: usado. 15 filas (marca y home); sin consultas nuevas ni candidatas a mejora.
- Validación: `npm run build`, `check_soal.py` y `seo_check.py` OK.
- Problemas: ninguno. Pendiente humano: desbloquear red para los panduan.

## 2026-12-24 — página nueva
- Tarea: nueva (`topik`), jueves, sin mejora. El panduan sigue `blocked`.
- URL: https://pelajaranai.com/soal-aljabar-kelas-7/
- Keyword: «soal aljabar kelas 7» (volumen ID 8.100).
- Search Console: usado. 17 filas (marca y home); sin consultas nuevas ni candidatas a mejora.
- Validación: `npm run build`, `check_soal.py` y `seo_check.py` OK.
- Problemas: ninguno. Pendiente humano: desbloquear red para los panduan.

## 2026-12-25 — página nueva
- Tarea: nueva (`topik`), viernes, sin mejora. El panduan sigue `blocked`.
- URL: https://pelajaranai.com/soal-bilangan-bulat-kelas-7/
- Keyword: «soal bilangan bulat kelas 7» (volumen ID 3.600).
- Search Console: usado. 17 filas (marca y home); sin consultas nuevas ni candidatas a mejora.
- Validación: `npm run build`, `check_soal.py` y `seo_check.py` OK.
- Problemas: ninguno. Pendiente humano: desbloquear red para los panduan.

## 2026-12-26 — página nueva
- Tarea: nueva (`ujian`), sábado, sin mejora. El panduan sigue `blocked`.
- URL: https://pelajaranai.com/soal-tka-sma/
- Keyword: «soal tka sma» (volumen ID 2.900).
- Search Console: usado. 21 filas (marca y home); sin consultas nuevas ni candidatas a mejora.
- Validación: `npm run build`, `check_soal.py` y `seo_check.py` OK.
- Problemas: ninguno. Pendiente humano: desbloquear red para los panduan.

## 2026-12-27 — página nueva
- Tarea: nueva (`kelas`), domingo pero sin candidatas a mejora (ninguna página con 300+ impresiones), así que 2a. El panduan sigue `blocked`.
- URL: https://pelajaranai.com/soal-bahasa-indonesia-kelas-6/
- Keyword: «soal bahasa indonesia kelas 6» (volumen ID 2.400).
- Search Console: usado. 24 filas (marca y home); sin consultas nuevas ni candidatas a mejora.
- Validación: `npm run build`, `check_soal.py` y `seo_check.py` OK.
- Problemas: ninguno. Pendiente humano: desbloquear red para los panduan.

## 2026-12-28 — página nueva
- Tarea: nueva (`kelas`), lunes, sin mejora. El panduan sigue `blocked`.
- URL: https://pelajaranai.com/soal-ipas-kelas-6/
- Keyword: «soal ipas kelas 6» (volumen ID 2.400).
- Search Console: usado. 25 filas (marca y home); sin consultas nuevas ni candidatas a mejora.
- Validación: `npm run build`, `check_soal.py` y `seo_check.py` OK.
- Problemas: ninguno. Pendiente humano: desbloquear red para los panduan.

## 2026-12-29 — página nueva
- Tarea: nueva (`topik`), martes, sin mejora. El panduan sigue `blocked`.
- URL: https://pelajaranai.com/soal-persamaan-linear-satu-variabel/
- Keyword: «soal persamaan linear satu variabel» (volumen ID 2.400).
- Search Console: usado. 25 filas (marca y home); sin consultas nuevas ni candidatas a mejora.
- Validación: `npm run build`, `check_soal.py` y `seo_check.py` OK.
- Problemas: ninguno. Pendiente humano: desbloquear red para los panduan.

## 2026-12-30 — página nueva
- Tarea: nueva (`kelas`), miércoles, sin mejora. Intento de panduan (`aplikasi-jawab-soal`): WebFetch ENOTFOUND para pelajaranai.com y qanda.ai, no se pudo verificar nada; el item sigue `todo` (no se marcó blocked: solo se probaron dos dominios).
- URL: https://pelajaranai.com/soal-ipas-kelas-4/
- Keyword: «soal ipas kelas 4» (volumen ID 1.900).
- Search Console: usado. 26 filas (marca, home y páginas de soal); sin consultas nuevas ni candidatas a mejora.
- Validación: `npm run build`, `check_soal.py` y `seo_check.py` OK.
- Problemas: ninguno. Pendiente humano: permitir pelajaranai.com y las webs oficiales de apps en la red del entorno para los panduan.

## 2026-12-31 — página nueva
- Tarea: nueva (`kelas`), jueves, sin mejora. El panduan sigue `blocked`; el primer `todo` no es panduan.
- URL: https://pelajaranai.com/soal-ipas-kelas-5/
- Keyword: «soal ipas kelas 5» (volumen ID 1.900).
- Search Console: usado. 28 filas (marca, home y páginas de soal); sin consultas nuevas ni candidatas a mejora.
- Validación: `npm run build`, `check_soal.py` y `seo_check.py` OK.
- Problemas: ninguno. Pendiente humano: permitir pelajaranai.com y las webs oficiales de apps en la red del entorno para los panduan.

## 2027-01-01 — página nueva
- Tarea: nueva (`topik`), viernes, sin mejora. El panduan sigue `blocked`; el primer `todo` no es panduan.
- URL: https://pelajaranai.com/soal-statistika-kelas-8/
- Keyword: «soal statistika kelas 8» (volumen ID 1.900).
- Search Console: usado. 28 filas (marca, home y páginas de soal); sin consultas nuevas ni candidatas a mejora.
- Validación: `npm run build`, `check_soal.py` y `seo_check.py` OK.
- Problemas: ninguno. Pendiente humano: permitir pelajaranai.com y las webs oficiales de apps en la red del entorno para los panduan.

## 2027-01-02 — página nueva
- Tarea: nueva (`topik`), sábado, sin mejora. El panduan sigue `blocked`; el primer `todo` no es panduan.
- URL: https://pelajaranai.com/soal-peluang-kelas-8/
- Keyword: «soal peluang kelas 8» (volumen ID 1.600).
- Search Console: usado. 28 filas (marca, home y páginas de soal); sin consultas nuevas ni candidatas a mejora.
- Validación: `npm run build`, `check_soal.py` y `seo_check.py` OK.
- Problemas: ninguno. Pendiente humano: permitir pelajaranai.com y las webs oficiales de apps en la red del entorno para los panduan.
