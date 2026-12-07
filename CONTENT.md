# Formato de las páginas de estudio (pelajaranai.com)

Cada página es un archivo JSON en `src/content/halaman/<slug>.json`.
Slug: `soal-<mapel-con-guiones>-kelas-<n>` (p. ej. `soal-bahasa-inggris-kelas-7`).

Público: alumnos de SMP/SMA en Indonesia, Kurikulum Merdeka. Todo en bahasa Indonesia natural
(salvo las preguntas de Bahasa Inggris, que van en inglés con `pembahasan` en indonesio).

```json
{
  "slug": "soal-matematika-kelas-7",
  "mapel": "Matematika",            // nombre visible
  "kelas": 7,
  "jenjang": "SMP",                 // SMP (7-9) o SMA (10-12)
  "title": "Soal Matematika Kelas 7 + Kunci Jawaban & Rangkuman Materi",   // <= 65 caracteres
  "description": "…",               // meta description 140-158 caracteres, menciona nº de soal, kunci jawaban, pembahasan y rangkuman
  "intro": "…",                     // 2-3 frases: qué cubre la página (bab del Kurikulum Merdeka, semester 1 y 2)
  "bab": [                          // 4-6 capítulos reales del Kurikulum Merdeka para esa mapel y kelas, en orden
    {
      "judul": "Bilangan Bulat",
      "semester": 1,
      "ringkasan": "…",             // 70-120 palabras, explicación clara
      "poin": ["…", "…", "…"],       // 3-5 puntos clave (fórmulas, definiciones, hechos)
      "contoh": "…"                 // opcional: un ejemplo resuelto corto
    }
  ],
  "soal": [                         // exactamente 20 preguntas de opción múltiple, repartidas entre los bab
    {
      "bab": "Bilangan Bulat",      // debe coincidir con un `judul` de bab
      "q": "Hasil dari (-12) + 7 - (-5) adalah …",
      "options": ["-10", "0", "10", "24"],   // exactamente 4, sin letras delante
      "answer": 1,                  // índice 0-3 de la correcta; varía la posición
      "pembahasan": "(-12) + 7 = -5, lalu -5 - (-5) = 0. Jawaban: 0."   // 1-3 frases, muestra el cálculo
    }
  ],
  "faq": [                          // 3-4 preguntas reales que haría un alumno (cómo estudiar, qué bab salen en PTS/PAS/SAS…)
    { "q": "…", "a": "…" }          // respuestas de 40-80 palabras
  ]
}
```

Reglas:
- Exactitud ante todo: resuelve cada pregunta tú mismo antes de escribirla; una sola opción correcta,
  distractores plausibles, `answer` apunta a la correcta. Nada de "semua benar" / "tidak ada yang benar".
- Mezcla de dificultad: ~6 fáciles, ~10 medias, ~4 difíciles (HOTS).
- Contenido original: no copies preguntas de otras webs.
- No menciones Pelajaran AI ni la app dentro del JSON (la plantilla ya añade la llamada a la app).
- JSON válido (UTF-8, sin comentarios, sin comas finales).
