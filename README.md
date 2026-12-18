# Paušek Dental — web stranica (pausekdental.hr)

> Dokumentacija: [`upute/`](upute/) (urednici, pregled sustava, tehnička dokumentacija) · [`HANDOVER.md`](HANDOVER.md) (primopredaja, incidenti) · [`CHANGELOG.md`](CHANGELOG.md).

Web stranica: Ordinacija dentalne medicine Đurđica Paušek, dr. med. dent. Statična stranica izgrađena u Astro frameworku; sadržaj (novosti, naslov naslovnice, usluge, tim, o ordinaciji, kontakt i radno vrijeme) uređuje se kroz Pages CMS i sprema u ovaj repozitorij.

- **Domena:** https://pausekdental.hr (prelazak s postojeće stranice tek nakon odobrenja)
- **Hosting:** GitHub Pages (objava preko GitHub Actions); planirano Cloudflare Pages
- **CMS:** [Pages CMS](https://app.pagescms.org/) — ulaz preko `/admin`
- **Povijest promjena:** [`CHANGELOG.md`](CHANGELOG.md) — svaka promjena se upisuje, najnovije na vrhu

## Uređivanje sadržaja (bez programiranja)

1. Otvori `/admin` i prijavi se GitHub računom koji ima pristup repozitoriju.
2. Uredi što treba:
   - **Novosti** — dodaj, uredi ili obriši objavu; polje Oznaka „Novo“ dodaje oznaku na kartici; traku s najnovijom novošću na naslovnici uključuje „Naslovnica → Prikaži najnoviju novost ispod naslova“
   - **Naslovnica** — glavni naslov i tekst ispod njega
   - **Usluge** — kategorije, usluge, ikona uz svaku uslugu, oznaka „Novo“
   - **Tim** — članovi i fotografije (uspravne, npr. 1200×1500)
   - **O ordinaciji** — tekst, što pokriva HZZO, vanstandardne usluge
   - **Kontakt i radno vrijeme**
   - **Pravila privatnosti** i **Impressum** — tekst pravnih stranica (podaci o ordinaciji dolaze iz Kontakta)
3. Spremi. Promjena se zapisuje u repozitorij i stranica se sama objavi za otprilike jednu minutu.

Što se u CMS-u može uređivati određuje datoteka `.pages.yml`.

## Gdje je što

| Što | Gdje |
|---|---|
| Stranice | `src/pages/` (naslovnica, novosti, privatnost, impressum, 404, admin, sitemap) |
| Zajednički okvir (zaglavlje, izbornik, podnožje) | `src/layouts/Base.astro` |
| Simboli zubi i ikone usluga | `src/components/Sprite.astro` |
| Karta (vlastita, iz OpenStreetMap podataka) | `src/components/karta.svg` |
| Novosti | `src/content/novosti/*.mdoc` |
| Podaci iz CMS-a | `src/data/*.json` |
| Slike | `public/images/` |
| Izgled (CSS) i interakcije (JS) | `public/style.css`, `public/site.js` |
| Fontovi (poslužuju se s vlastite domene) | `public/fonts/` |
| Objava i rezervna kopija | `.github/workflows/` |

## Lokalni razvoj

```bash
npm install
npm run dev       # http://localhost:4321
npm run build     # izlaz u dist/
```

## Objava

`.github/workflows/deploy-pages.yml` gradi i objavljuje svaki commit na `main` (Settings → Pages → Source: GitHub Actions), uz repo varijable `ENABLE_GITHUB_PAGES=true`, `PAGES_BASE_PATH` (npr. `website` za staging na pausek-dental.github.io/website, prazno za vlastitu domenu) i `PAGES_SITE_URL`.

Ako se repozitorij ikad preimenuje ili premjesti, promijeniti putanju u `src/pages/admin.astro`.
