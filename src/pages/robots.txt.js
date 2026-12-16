// robots.txt s ispravnim putanjama i na probnoj adresi (SITE_URL + BASE_PATH), isto kao sitemap.xml.js.
const basePath = (process.env.BASE_PATH ?? '').trim().replace(/^\/+|\/+$/g, '');
const prefix = basePath ? `/${basePath}` : '';
const SITE = (import.meta.env.SITE ?? 'https://pausekdental.hr').replace(/\/$/, '') + prefix;

export function GET() {
  const body = `User-agent: *\nAllow: /\nDisallow: ${prefix}/admin\n\nSitemap: ${SITE}/sitemap.xml\n`;
  return new Response(body, { headers: { 'Content-Type': 'text/plain; charset=utf-8' } });
}
