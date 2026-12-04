import { getCollection } from 'astro:content';

// Novosti sortirane: najnovije prve; one bez datuma na kraju.
export async function sveNovosti() {
  const n = await getCollection('novosti');
  return n.sort((a, b) => (b.data.date?.getTime() ?? -Infinity) - (a.data.date?.getTime() ?? -Infinity));
}
