// Provjera da je .pages.yml (konfiguracija Pages CMS-a) ispravan YAML.
// Neispravan YAML ne ruši stranicu, ali CMS ga ne može pročitati — zato build ovdje staje.
// Česta zamka: „dvotočka i razmak“ unutar teksta bez navodnika (npr. „Foto: Ivan“) — takav tekst stavite u jednostruke navodnike.
import { readFileSync } from 'node:fs';
import { parseDocument } from 'yaml';
const doc = parseDocument(readFileSync(new URL('../.pages.yml', import.meta.url), 'utf8'));
if (doc.errors.length) {
  for (const e of doc.errors) console.error('.pages.yml: ' + e.message);
  process.exit(1);
}
console.log('.pages.yml: ispravan YAML');
