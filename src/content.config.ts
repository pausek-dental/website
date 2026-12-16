import { defineCollection, z } from 'astro:content';
import { glob } from 'astro/loaders';

const novosti = defineCollection({
  loader: glob({ pattern: '*.mdoc', base: './src/content/novosti' }),
  schema: z.object({
    title: z.string(),
    // Datum je opcionalan: bez datuma novost ide na kraj popisa i datum se ne prikazuje.
    date: z.coerce.date().nullable().optional(),
    kategorija: z.string().optional().default(''),
    summary: z.string().optional().default(''),
    istaknuto: z.boolean().optional().default(false),
    // Teme i boje: src/lib/teme.js
    tema: z.enum(['standardna', 'blagdani', 'uskrs', 'popust', 'ljeto']).optional().default('standardna'),
    boja: z.enum(['automatska', 'zuta', 'koraljna', 'mint', 'ruzicasta', 'lila', 'plava', 'crvena', 'zelena', 'tamna']).optional().default('automatska'),
    ikona: z.string().optional().default('endodoncija'),
    coverImage: z.string().nullable().optional(),
    // Potpis ispod naslovne slike (npr. „Foto: Ivan Horvat"); opcionalno.
    coverPotpis: z.string().optional().default(''),
  }),
});

export const collections = { novosti };
