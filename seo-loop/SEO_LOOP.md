# Bucle SEO diario — pelajaranai.com

Lo ejecuta cada mañana una tarea programada en la nube de Claude Code, sin depender de ningún ordenador. **Una ejecución = como mucho UNA página nueva o UNA mejora.** La constancia gana al volumen.

## El método

El método junta lo que comparten tres creadores de apps con tráfico orgánico:

- **Vaultaire, de Rasty Turek:**
  - Publica una página al día, sacada de Search Console: consultas con impresiones y pocos clics.
  - Usa plantillas fijas con schema completo.
  - Enlaza cada página nueva desde las que ya posicionan.
  - Avisa a Bing por IndexNow.
- **Math Zen, de Ivan Terekhin:**
  - Su receta es la constancia: «Just stay consistent and post content».
  - Organiza el contenido en familias por examen, tema y teorema, que aquí son `ujian`, `topik` y `rumus`.
  - Hace un envío a Bing en cada publicación.
- **Viksva:**
  - Mantiene una web por app, con los mismos bloques en cada página: FAQ, schema y llamada a la app.
  - Tiene calculadoras y quizzes como puerta de entrada.

## Paso 0 — Contexto

- `HOY=$(TZ=Asia/Jakarta date +%F)` y `DIA=$(TZ=Asia/Jakarta date +%u)`, donde 7 es domingo.
- Lee:
  - `CONTENT.md`: formato y reglas de las páginas. **Es obligatorio.**
  - `seo-loop/backlog.json`
  - Las últimas 10 entradas de `seo-loop/LOG.md`
  - La lista de `src/content/halaman/`

## Paso 1 — Search Console, si está disponible

Si tienes la herramienta `get_search_console_performance` de OpenSEO, llámala así:

- `projectId: "d79c5b96-a888-4200-a940-5e51f24c15b6"`
- `dimensions: ["query","page"]`
- `dateRange: "last_28_days"`
- `rowLimit: 500`

Si no está, sigue sin ella y apúntalo en el log.

Qué hacer con los datos:

- **Consultas sin página propia.** Si una consulta tiene 30 impresiones o más, posición media por encima de 8 y ninguna página propia sobre ese tema, añádela al principio del backlog con `"source": "gsc"`. No la añadas si es una variante de una página que ya existe: eso es canibalización.
- **Candidatas a mejora.** Una página es candidata si tiene 300 impresiones o más, posición 10 o mejor y CTR por debajo del 1,5 %.

## Paso 2 — Elige la tarea de hoy

- **Domingo**, si hay candidata a mejora: haz el 2b.
- **Cualquier otro caso:** haz el 2a.

### 2a. Página nueva

1. Coge el primer item del backlog con `status: "todo"`.
   - Si ya existe `src/content/halaman/<slug>.json`, márcalo `skip` con el motivo y pasa al siguiente.
   - Haz lo mismo si otra página ya responde a la misma búsqueda.
2. Escribe `src/content/halaman/<slug>.json` según `CONTENT.md`, con estos campos además de los de siempre:
   - **`jenis`, `mapel`, `kelas`, `jenjang` y `label`:** cópialos del backlog. `label` solo si el item lo trae.
   - **`h1`:** obligatorio si `jenis` no es `kelas`. Ejemplos:
     - «Soal Aljabar Kelas 7 + Kunci Jawaban dan Pembahasan»
     - «Rumus Luas Lingkaran + Contoh Soal dan Pembahasan»
     - «Latihan Soal TKA SD 2026 + Kunci Jawaban»
   - **`title`:** como mucho 65 caracteres, empezando por la keyword exacta del backlog.
   - **`description`:** de 140 a 158 caracteres.
   - **`topik` y `rumus`:**
     - De 1 a 3 `bab`, cada una centrada en el tema (subbab).
     - `ringkasan` de 120 a 200 palabras.
     - `contoh` obligatorio, resuelto paso a paso.
     - 20 soal.
     - En `rumus`, la fórmula va en `poin`, con la explicación de cada variable.
   - **`ujian`:**
     - Cada `bab` es un área del examen. Para la TKA: Matematika (Numerasi) y Bahasa Indonesia (Literasi).
     - 20 soal con el estilo del examen.
     - Pon en la FAQ qué es el examen, sin inventar fechas oficiales.
   - **SD, de kelas 1 a 6:** lenguaje más sencillo. Es Kurikulum Merdeka Fase A, B y C.
3. **Exactitud.** Resuelve tú cada soal antes de escribirla:
   - Una sola opción correcta.
   - Reparte la posición de la respuesta entre A, B, C y D.
   - Distractores plausibles.
   - Nada de «semua benar».
   - El contenido tiene que ser original: no copies de otras webs.
4. **Valida** con estos comandos. Tienen que pasar sin errores.

   ```bash
   npm ci && npm run build
   python3 .github/scripts/check_soal.py src/content/halaman/<slug>.json
   python3 .github/scripts/seo_check.py --root dist --site https://pelajaranai.com --sitemap dist/sitemap-0.xml <slug>/index.html
   ```

5. Marca el item del backlog como `"status": "done", "date": HOY`.

### 2b. Mejora de una página existente (domingos)

Coge la candidata con más impresiones.

- Reescribe `title` y `description` para que respondan a las consultas reales de Search Console.
- Si las consultas piden algo que falta, añade de 3 a 5 soal o una `faq` sobre eso.
- No cambies el `slug`.
- Valida igual que en el 2a.

## Paso 3 — Publicar

```bash
git checkout -b claude/seo-$HOY
git add src/content/halaman seo-loop
git commit -m "feat(seo): <slug> — <keyword>"
git push -u origin claude/seo-$HOY
```

- **Nunca hagas push a `main`.** El workflow `.github/workflows/seo-loop.yml` vuelve a validar, fusiona en `main`, despliega en GitHub Pages y avisa a IndexNow.
- **Si el entorno no te deja crear esa rama,** usa una que empiece por `claude/seo-` y explícalo en el log.

## Paso 4 — Registro

Añade al final de `seo-loop/LOG.md` una entrada con:

- fecha
- tarea (nueva o mejora)
- URL
- keyword y volumen
- si se usaron datos de Search Console
- resultado de la validación
- cualquier problema

Va en el mismo commit.

## Reglas duras

- **Solo puedes tocar** `src/content/halaman/*.json`, `seo-loop/backlog.json` y `seo-loop/LOG.md`.
  - Nada de plantillas, configuración, workflows ni dependencias.
  - Si hace falta cambiar una plantilla, escríbelo en el log como «Necesita humano» y para.
- **Si la validación falla dos veces,** no publiques la página. Sube solo el `LOG.md` con el motivo, por el mismo camino de rama `claude/seo-`.
- **No escribas nada sobre la app dentro del JSON.** La plantilla ya pone la llamada a Pelajaran AI.
- **Una página por ejecución.** Ni lotes ni varias páginas.
