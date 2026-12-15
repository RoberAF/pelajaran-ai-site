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

// Panduan: honest "best apps" / comparison guides (format used by vaultaire.app), rendered at /panduan/<slug>/.
const panduan = defineCollection({
  loader: glob({ pattern: '*.json', base: './src/content/panduan' }),
  schema: z.object({
    slug: z.string(),
    title: z.string(),
    description: z.string(),
    h1: z.string(),
    intro: z.string(),
    diperbarui: z.string().regex(/^\d{4}-\d{2}-\d{2}$/),
    kriteria: z.array(z.string()).min(3),
    aplikasi: z.array(z.object({
      nama: z.string(),
      cocok_untuk: z.string(),
      harga: z.string(),
      platform: z.string(),
      ringkasan: z.string(),
      kelebihan: z.array(z.string()).min(1),
      kekurangan: z.array(z.string()).min(1),
      url: z.string().url(),
      milik_kami: z.boolean().default(false),
    })).min(4).max(8),
    bagian: z.array(z.object({ judul: z.string(), isi: z.string(), poin: z.array(z.string()).optional() })).default([]),
    faq: z.array(z.object({ q: z.string(), a: z.string() })).min(3),
    sumber: z.array(z.object({ nama: z.string(), url: z.string().url() })).min(1),
  }),
});

export const collections = { halaman, panduan };
