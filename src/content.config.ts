import { defineCollection, z } from 'astro:content';
import { glob } from 'astro/loaders';

const novosti = defineCollection({
  loader: glob({ pattern: '*.mdoc', base: './src/content/novosti' }),
  schema: z.object({
    title: z.string(),
    // Datum je opcionalan: bez datuma novost ide na kraj popisa i datum se ne prikazuje.
    date: z.preprocess((v) => (v === '' ? null : v), z.coerce.date().nullable().optional()),
    kategorija: z.string().nullish().transform((v) => v ?? ''),
    summary: z.string().nullish().transform((v) => v ?? ''),
    istaknuto: z.boolean().nullish().transform((v) => v ?? false),
    // Teme i boje: src/lib/teme.js. Prazna ili nepoznata vrijednost (npr. stari unos) ne ruši izgradnju — vraća se na zadano.
    tema: z.enum(['standardna', 'blagdani', 'uskrs', 'popust', 'ljeto', 'obavijest']).catch('standardna'),
    boja: z.enum(['automatska', 'zuta', 'koraljna', 'mint', 'ruzicasta', 'lila', 'plava', 'crvena', 'zelena', 'tamna']).catch('automatska'),
    ikona: z.string().nullish().transform((v) => v || 'endodoncija'),
    coverImage: z.string().nullish().transform((v) => v || null),
    // Potpis ispod naslovne slike (npr. „Foto: Ivan Horvat“); opcionalno.
    coverPotpis: z.string().nullish().transform((v) => v ?? ''),
    coverAlt: z.string().nullish().transform((v) => v ?? ''),
  }),
});

// Samostalne stranice (npr. Pravila privatnosti) — jedan .mdoc po stranici, uređuje se u Pages CMS-u.
const stranice = defineCollection({
  loader: glob({ pattern: '*.mdoc', base: './src/content/stranice' }),
  schema: z.object({
    title: z.string(),
    azurirano: z.preprocess((v) => (v === '' ? null : v), z.coerce.date().nullable().optional()),
  }),
});

export const collections = { novosti, stranice };
