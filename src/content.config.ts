import { defineCollection, z } from 'astro:content';
import { glob } from 'astro/loaders';

const halaman = defineCollection({
  loader: glob({ pattern: '*.json', base: './src/content/halaman' }),
  schema: z.object({
    slug: z.string(),
    mapel: z.string(),
    kelas: z.number().int().min(1).max(12),
    jenjang: z.enum(['SD', 'SMP', 'SMA']),
    jenis: z.enum(['kelas', 'topik', 'rumus', 'ujian']).default('kelas'),
    label: z.string().optional(),
    h1: z.string().optional(),
    title: z.string(),
    description: z.string(),
    intro: z.string(),
    bab: z.array(z.object({
      judul: z.string(),
      semester: z.number().int().min(1).max(2),
      ringkasan: z.string(),
      poin: z.array(z.string()),
      contoh: z.string().optional(),
    })).min(1),
    soal: z.array(z.object({
      bab: z.string(),
      q: z.string(),
      options: z.array(z.string()).length(4),
      answer: z.number().int().min(0).max(3),
      pembahasan: z.string(),
    })).min(10),
    faq: z.array(z.object({ q: z.string(), a: z.string() })),
  }),
});

export const collections = { halaman };
