// Ugradnja SVG simbola izravno u stranicu (bez <use>), za ikone u blokovima usluga.
// Safari sporo iscrtava <use> koji pokazuje na simbol koji i sam sadrži <use> (ikone usluga → zub):
// to je stvaralo trzaj pri scrollu kad blok usluge uđe na ekran. Ovdje se simbol iz Sprite.astro
// razvije u obične oblike već pri izgradnji, a ugniježđeni <use> postaje ugniježđeni <svg>.
import sprite from '../components/Sprite.astro?raw';

const SIMBOLI = {};
for (const m of sprite.matchAll(/<symbol id="([^"]+)" viewBox="([^"]+)">([\s\S]*?)<\/symbol>/g)) {
  SIMBOLI[m[1]] = { viewBox: m[2], sadrzaj: m[3] };
}

const razvij = (html, dubina = 0) =>
  dubina > 4 ? html : html.replace(/<use href="#([^"]+)"([^>]*?)\/?>(?:<\/use>)?/g, (cijelo, id, attrs) => {
    const s = SIMBOLI[id];
    if (!s) return cijelo;
    return `<svg viewBox="${s.viewBox}"${attrs.replace(/\s+$/, '')}>${razvij(s.sadrzaj, dubina + 1)}</svg>`;
  });

/** Unutrašnjost simbola `id` bez ijednog <use> (za umetanje u <svg viewBox=…>). */
export const ikona = (id) => (SIMBOLI[id] ? razvij(SIMBOLI[id].sadrzaj) : '');
export const viewBox = (id) => SIMBOLI[id]?.viewBox ?? '0 0 100 100';
