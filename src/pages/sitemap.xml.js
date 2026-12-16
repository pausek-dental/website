// Jednostavan sitemap.xml: statične stranice + sve novosti.
import { getCollection } from 'astro:content';

// Osnovna adresa = SITE_URL (+ BASE_PATH na probnoj adresi), isto kao canonical u Base.astro.
const basePath = (process.env.BASE_PATH ?? '').trim().replace(/^\/+|\/+$/g, '');
const SITE = (import.meta.env.SITE ?? 'https://pausekdental.hr').replace(/\/$/, '') + (basePath ? `/${basePath}` : '');
const stranice = ['/', '/novosti/', '/privatnost/', '/impressum/'];

export async function GET() {
  const novosti = await getCollection('novosti');
  const urls = [
    ...stranice.map((p) => ({ loc: SITE + p })),
    ...novosti.map((n) => ({ loc: `${SITE}/novosti/${n.id}/`, lastmod: n.data.date ? n.data.date.toISOString().slice(0, 10) : '' })),
  ];
  const body =
    '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' +
    urls.map((u) => `  <url><loc>${u.loc}</loc>${u.lastmod ? `<lastmod>${u.lastmod}</lastmod>` : ''}</url>`).join('\n') +
    '\n</urlset>\n';
  return new Response(body, { headers: { 'Content-Type': 'application/xml; charset=utf-8' } });
}
