# Tehnička dokumentacija — Paušek Dental

Za osobu koja preuzima održavanje stranice. Pretpostavlja poznavanje Gita, Node.js-a i osnova web-razvoja; ne pretpostavlja nikakvo znanje o ovom projektu.

**Stanje na dan:** 18. prosinca 2026.

Povezano: [`infrastruktura.pdf`](infrastruktura.pdf) (pregled za vlasnicu), [`upute-za-uredjivanje.pdf`](upute-za-uredjivanje.pdf) (urednici), [`../HANDOVER.md`](../HANDOVER.md) (vlasništvo, računi, incidenti), [`../CHANGELOG.md`](../CHANGELOG.md) (povijest promjena).

## 1. Sažetak

- Statična stranica: **Astro 7** + **@astrojs/markdoc**. Nema baze, nema poslužiteljskog koda, nema kolačića, nema obrasca.
- Sadržaj je u repozitoriju (`.mdoc` i `.json`); urednici ga mijenjaju kroz **Pages CMS**, koji sprema commit izravno na `main`.
- Svaki commit na `main` gradi i objavljuje stranicu na **GitHub Pages** (GitHub Actions).
- Stranica ne ovisi ni o jednom vanjskom servisu u radu: fontovi, slike i karta su lokalni.

## 2. Gdje je što

| Što | Gdje |
|---|---|
| Repozitorij | GitHub `pausek-dental/website`, grana `main` = produkcija |
| Hosting | GitHub Pages, zasad probna adresa `https://pausek-dental.github.io/website/` (podmapa `/website`) |
| CMS | Pages CMS, `app.pagescms.org`; prečica `/admin` (`src/pages/admin.astro`); GitHub aplikacija `pages-cms` instalirana na organizaciju (samo ovaj repo) |
| Domena | `pausekdental.hr`, registar .hr domena |
| DNS zona | `dns1.cdn.hr`, `dns2.cdn.hr` (hosting cyberfolks); `pausekdental.hr` A → `185.58.73.211`; `www` i `mail` CNAME → apex; `webmail`, `ftp`, `cpanel` A → `185.58.73.211` |
| E-pošta `@pausekdental.hr` | MX → `pausekdental.hr` (isti poslužitelj kao stara stranica) — nije dio stranice. SPF `~all` s adresama hostinga; DKIM `default`; DMARC `p=none` bez izvještaja |
| Stara stranica | WordPress 6.7.12 (tema „dentaris“) na istom poslužitelju; javno otkriva korisničko ime administratora (`/wp-json/wp/v2/users`), prijava `/wp-login.php` otvorena |
| Kopija izvan GitHuba | `mirror.yml` čeka pristupne podatke |
| Vanjski nadzor | nije postavljen |

**Pri prelasku domene na novu stranicu:** MX i `mail` (CNAME) pokazuju na sam apex (`pausekdental.hr`), koji je ujedno i adresa web poslužitelja. Promjena A zapisa apexa na GitHub Pages / Cloudflare **prekinula bi poštu**, a programi za poštu koji koriste `mail.pausekdental.hr` ostali bi bez poslužitelja. Prije prelaska: `mail` pretvoriti iz CNAME u A → `185.58.73.211`, MX prebaciti na `mail.pausekdental.hr`, pričekati TTL, provjeriti primanje i slanje pošte — tek onda mijenjati apex. SPF sadrži `+a` (apex): nakon prelaska apex više nije poslužitelj pošte, pa SPF provjeriti s hostingom (adresa `185.58.73.211` je u njemu i izravno). Uz prelazak: TXT zapis za verifikaciju domene u GitHub organizaciji (zaštita od preuzimanja poddomena). Zapise za poštu ne mijenjati bez dogovora s ordinacijom.

## 3. Lokalni rad

Potrebno: Node.js 24.

```bash
git pull --rebase            # urednici commitaju izravno na main
npm ci
npm run dev                  # http://127.0.0.1:4321
npm run build                # provjera .pages.yml + astro build + scripts/prefix-base-path.mjs → dist/
```

`scripts/provjeri-pages-yml.mjs` prije izgradnje provjerava je li `.pages.yml` ispravan YAML; ako nije, build (i objava) staje — inače bi CMS ostao bez konfiguracije, a stranica bi se i dalje objavljivala. Tekst s „dvotočkom i razmakom“ u `.pages.yml` stavite u jednostruke navodnike.

`scripts/prefix-base-path.mjs` nakon izgradnje dodaje prefiks putanjama kad je postavljena varijabla `BASE_PATH` (objava u podmapi, npr. `website`). Na vlastitoj domeni `BASE_PATH` je prazan ili `/`, pa skripta ne mijenja ništa.

Pregled bez poslužitelja: `BASE_PATH="<apsolutna putanja do dist>" npm run build`, zatim otvoriti `dist/index.html` u pregledniku. Nakon toga ponovno običan `npm run build`.

## 4. Struktura koda

| Putanja | Sadržaj |
|---|---|
| `src/layouts/Base.astro` | Zajednički okvir: `<head>` (CSP, Open Graph s `og:image`, ikone i manifest, schema.org `Dentist` s radnim vremenom, `logo` i `image`), zaglavlje, mobilni izbornik (dolje: gumb za poziv + pločice E-mail i Adresa s ikonama `k-mail`/`k-pin`; adresa vodi na Google Karte), podnožje, imenovani slot `head` (npr. preload naslovne slike). `style.css` i `site.js` učitavaju se s `?v=` + sažetkom sadržaja (cache-busting): nakon svake izmjene preglednik sigurno uzme novu datoteku, a ne staru iz predmemorije. Apsolutni URL-ovi (`og:image`, schema) = `SITE_URL` + `BASE_PATH` |
| `src/pages/` | `index`, `novosti/index`, `novosti/[slug]`, `privatnost` i `impressum` (oboje preko `src/components/PravnaStranica.astro`: okvir s podacima iz `kontakt.json` + tekst iz `src/content/stranice/<id>.mdoc`), `404`, `admin` (preusmjeravanje u CMS), `sitemap.xml.js`, `robots.txt.js` (oba s `SITE_URL` + `BASE_PATH`) |
| `src/components/Sprite.astro` | SVG simboli: logo (`logo`, boje preko `--logo-crown` / `--logo-root1` / `--logo-root2`; na tamnoj podlozi `--logo-crown: var(--paper)`), zubi (`t-*`), ikone usluga (`i-*`, dvobojne preko `--ib`/`--id`; ključevi = vrijednosti u CMS-u) i blagdanske pločice (`b-jelka`, `b-kapa`, `b-poklon`, `b-zvijezda`; boje preko `currentColor`, `--ib`, `--id`) |
| `src/components/NovostTraka.astro` | Traka s najnovijom novošću ispod naslova naslovnice (uključuje se poljem `prikaziNovost` u `naslovnica.json`): pločica s tekstom (koraljna; ili boja iz polja `boja` / boje teme preko `.boja-…`) + pločice (2×2 pločice teme ili ikona/slika novosti); na mobitelu pločice u redu iznad teksta. Stilovi su u samoj komponenti |
| `src/lib/ikone.js` | Razvija simbol iz `Sprite.astro` u obične SVG oblike pri izgradnji (`ikona(id)`, `viewBox(id)`); ugniježđeni `<use>` (ikona → zub) postaje ugniježđeni `<svg>`. Koristi se za ikone i velike zube u blokovima usluga na naslovnici: Safari sporo iscrtava ugniježđene `<use>` kad blok uđe na ekran (trzaj pri scrollu). |
| `src/lib/teme.js` | **Teme i boje novosti.** `TEME` (blagdani, uskrs, popust, ljeto, obavijest): zadana boja, boje inicijala i pločice navodnika te četiri pločice `[simbol, podloga, crtež, --ib, --id]`. `BOJE` (zuta, koraljna, mint, ruzicasta, lila, plava, crvena, zelena, tamna; `tamna: true` = bijeli tekst). `izgledNovosti(data)` vraća klase (`tematska tema-…`, `boja boja-… na-tamnom`), stil s `--ini`/`--nav` i pločice. **Nova tema:** dodati simbole u `Sprite.astro`, unos u `TEME`, vrijednost u `content.config.ts` i u `.pages.yml`. |
| `src/components/TemaPlocice.astro` | Četiri pločice teme (2×2, na užim ekranima u retku) u stilu mozaika zubi; na kartici u Novostima i u zaglavlju članka. Simboli: `b-*` Božić, `u-*` Uskrs, `p-*` popust, `l-*` ljeto, `o-*` obavijest (`Sprite.astro`). Paleta tema u `public/style.css`: `--t-lila`, `--b-crvena`, `--b-zelena`, `--b-jela`, `--b-medenjak`, `--b-zlatna`; boje podloge su klase `.boja-…` s varijablama `--tb`/`--tf`/`--tf2`/`--tl`/`--tk`. |
| `src/components/Footer.astro` | Zajednički footer (naziv, adresa, telefon, e-mail, ©) — uključen u `Base.astro`, dakle isti na svim stranicama; podaci iz `src/data/kontakt.json` |
| `src/components/karta.svg` | Karta okolice ordinacije (≈ 2,4 km), generirana skriptom `scripts/karta/generiraj.py` iz OpenStreetMap podataka; natpisi ulica uz ceste, ilustracije (žirafa u Maksimiru — na mobitelu druga žirafa s natpisom „ZOO →“ unutar vidljivog pojasa; kalkulator s π uz XV. gimnaziju). Upute za regeneriranje: `scripts/karta/README.md`. Uvozi se kao `?raw` |
| `src/content/novosti/*.mdoc` | Novosti (Markdoc); shema u `src/content.config.ts` |
| `src/content/stranice/*.mdoc` | Samostalne stranice (zbirka `stranice`: `title`, `azurirano`); `privatnost.mdoc`, `impressum.mdoc` |
| `src/data/*.json` | Podaci iz CMS-a: `naslovnica`, `usluge`, `tim`, `o-ordinaciji`, `kontakt` |
| `src/lib/` | `novosti.js` (redoslijed), `date.ts`, `tel.js`, `richtext.js` (samo `**podebljano**` i odlomci; sigurne poveznice) |
| `public/` | Poslužuje se nepromijenjeno: `style.css`, `site.js` (mozaik zubi, grafikon zubi — samopokretno poskakivanje završi unutar 5 s od prvog pokreta (mozaik 3 skoka, luk jedan val od 3,6 s), pa samo na prijelaz mišem, a CSS animacije u jednom prolazu, zbog WCAG 2.2.2 —, današnji dan u radnom vremenu, izbornik, animacije; otkrivanje sekcija `.rv` preko IntersectionObserver; intervali mozaika i „osmijeha“ rade samo dok su na ekranu (vidljivost se prati svojstvom `_vid` u skripti, **bez** mijenjanja klasa — promjena klase na velikom dijelu stranice usred scrolla stvarala je trzaj u Safariju); bez `backdrop-filter` na zaglavlju; ikone blokova usluga ugrađuju se bez `<use>`, a sami blokovi (`.s.rv`) imaju `will-change` + `contain:paint` da im sloj postoji prije otkrivanja; gdje je podržano (`@supports (animation-timeline: view())`) blokovi usluga se pojavljuju scroll-driven animacijom `s-ulaz` umjesto preko IntersectionObservera (iOS kasni s IO-om tijekom inercijskog scrolla → „iskakanje“) — vidi `src/lib/ikone.js`). Viewport meta ima `viewport-fit=cover` (iOS 26: inače se zona ispod plutajuće trake ne računa u visinu); `.wrap` ima vodoravni razmak `max(--pad, env(safe-area-inset-*))`. Naslovnica na mobitelu: `min-height: calc(100lvh - 62px)` (puna visina i u Safariju s plutajućom trakom), donji razmak teksta `100lvh - 100svh`, `frame-guard.js`, `fonts/` (Playfair Display za naslove, sans za sučelje, **Source Serif 4** za tekst članaka i sažetke — SIL OFL, licenca u `fonts/OFL-SourceSerif4.txt`; CSS varijabla `--text-serif`), `images/`, `.well-known/security.txt`, `_headers`; logo i ikone: `logo.svg`, `logo-reversed.svg`, `favicon.svg` (zasebno crtan za 16 px), `favicon.ico` (16/32/48), `apple-touch-icon.png`, `icon-192.png`, `icon-512.png` (i maskable), `site.webmanifest`, `og-image.png` (1200×630) |
| `.pages.yml` | Definicija CMS-a: koje zbirke i polja urednik vidi |
| `.github/` | `workflows/deploy-pages.yml`, `monitor.yml`, `mirror.yml`; `dependabot.yml` |
| `upute/` | Dokumentacija; nije dio objavljene stranice |

## 5. Sadržajni model (CMS)

| U CMS-u | Datoteka | Koristi se na |
|---|---|---|
| Novosti | `src/content/novosti/*.mdoc` (`title`, `date`, `summary`, `istaknuto`, `tema` = `standardna`/`blagdani`/`uskrs`/`popust`/`ljeto`/`obavijest`, `boja` = `automatska`/`zuta`/`koraljna`/`mint`/`ruzicasta`/`lila`/`plava`/`crvena`/`zelena`/`tamna`, `ikona`, `coverImage`, `coverPotpis`, `coverAlt`) | `/novosti` (`istaknuto` = oznaka „Novo“ na kartici; tema = boja + pločice teme; `boja` nadjačava boju teme ili uobičajenu boju kartice), najnovija i u traci na naslovnici |
| Naslovnica (naslov) | `src/data/naslovnica.json` (`naslov`, `podnaslov`, `prikaziNovost`) | vrh naslovnice; `prikaziNovost` = traka s najnovijom novošću |
| Usluge | `src/data/usluge.json` (`kategorije[].stavke[]` s `ikona` i `novo`) | naslovnica, `#usluge` |
| Tim | `src/data/tim.json` (`uvod`, `okviriBezFotografije`, `clanovi[]`) | naslovnica, `#tim`; `okviriBezFotografije: true` = obojeni okvir s inicijalima i bez fotografije (zadano uključeno, kao i `prikaziNovost`) |
| O ordinaciji | `src/data/o-ordinaciji.json` | naslovnica, `#o-ordinaciji` |
| Kontakt i radno vrijeme | `src/data/kontakt.json` | zaglavlje, izbornik, `#kontakt`, podnožje, schema.org, okvir „Voditelj obrade“ na `/privatnost` |
| Pravila privatnosti | `src/content/stranice/privatnost.mdoc` (`title`, `azurirano`, tekst) | `/privatnost/`, poveznica u podnožju (`Footer.astro`), `sitemap.xml` |
| Impressum | `src/content/stranice/impressum.mdoc` (`title`, `azurirano`, tekst) | `/impressum/` (čl. 6. Zakona o elektroničkoj trgovini), poveznica u podnožju, `sitemap.xml` |

Slike iz CMS-a spremaju se u `public/images/` (`novosti/`, `tim/`) i poslužuju s `/images/`. Dopušteni formati: jpg, jpeg, png, webp (SVG se ne može učitati).

Popisi u CMS-u (`kategorije`, `stavke`, `clanovi`, `radnoVrijeme`) su sklopljeni i prikazuju sažetak (`list.collapsible.summary`), npr. „Ponedjeljak: 13:00 – 20:30 h“.

**Novo polje u CMS-u:** dodati ga u `.pages.yml`, zatim (za novosti) u shemu u `src/content.config.ts`, pa ga ispisati u odgovarajućoj stranici. Polje koje postoji u `.pages.yml`, a nema ga u shemi, Astro tiho odbacuje. Obrnuto, ključ u JSON-u koji nije u `.pages.yml` CMS može izbrisati pri spremanju.

**Nova ikona usluge:** dodati simbol `i-<ključ>` u `Sprite.astro` i ključ u obje liste `values` u `.pages.yml` (novosti → `ikona`, usluge → `stavke` → `ikona`).

`radnoVrijeme[].dan` mora biti puni naziv dana (Ponedjeljak…Nedjelja) — po njemu `site.js` ističe današnji dan, a `Base.astro` gradi `openingHours` za schema.org (vrijeme se čita regexom `HH:MM … HH:MM`, dodatak „h“ ne smeta). Adresa za schema.org također se uzima iz `adresa`: dio prije prvog zareza je `streetAddress`, ostatak `addressLocality` (zadano „Zagreb“) — zato `adresa` treba ostati u obliku „Ulica i broj, Grad“.

Adresa novosti nastaje iz imena datoteke. Preimenovanje datoteke mijenja adresu i ruši stare poveznice.

## 6. Objava

`deploy-pages.yml` se pokreće na svaki push na `main`: `withastro/action` (Node 24) gradi stranicu, `actions/deploy-pages` je objavljuje. Ako izgradnja padne, živa stranica ostaje na prethodnoj verziji.

Repozitorijske varijable (Settings → Secrets and variables → Actions → Variables):

| Varijabla | Sada (probna adresa) | Na domeni |
|---|---|---|
| `ENABLE_GITHUB_PAGES` | `true` | `true` (ili `false` ako hosting prelazi na Cloudflare Pages) |
| `PAGES_SITE_URL` | `https://pausek-dental.github.io` | `https://pausekdental.hr` |
| `PAGES_BASE_PATH` | `website` | prazno ili `/` |
| `MONITOR_URL` | (nije postavljena; zadano probna adresa) | `https://pausekdental.hr` |
| `MONITOR_WWW` | — | `https://www.pausekdental.hr` |

**Pastelna kopija (privremeno, od 18. 12. 2026.):** `npm run build` nakon glavne izgradnje pokreće `scripts/pastel-build.mjs`, koji istu stranicu gradi još jednom s `PALETA=pastel` u podmapu `/pastel/` (na stagingu https://pausek-dental.github.io/website/pastel/). U toj kopiji `Base.astro` učitava `public/pastel.css` poslije `style.css`, stavlja `noindex`, izostavlja JSON-LD i prikazuje oznaku „Prijedlog: pastelne boje“ s poveznicom na istu stranicu u izvornim bojama; iz kopije se brišu `admin/`, `404.html`, `robots.txt`, `sitemap.xml`, `_headers`, `.well-known/`. Ništa se ne sprema u preglednik. Isključivanje: `PASTEL=0`. **Kad ordinacija odluči:** ako odabere pastelne boje, u `Base.astro` učitavati `pastel.css` uvijek (i maknuti oznaku); u oba slučaja ukloniti `scripts/pastel-build.mjs` i njegov korak u `package.json`.

Provjera nakon objave: `gh run list -R pausek-dental/website` → zadnji „Deploy to GitHub Pages“ je zelen i odnosi se na vaš commit; stranica vraća 200 i prikazuje izmjenu.

## 7. Sigurnost

- **CSP** se šalje kao `<meta>` u `Base.astro` (konstanta `csp`), jer GitHub Pages ne može slati vlastita HTTP zaglavlja: `script-src 'self'` (nema inline skripti — JSON-LD je podatak, ne skripta), `connect-src 'self'`, `object-src 'none'`, `base-uri 'self'`, `form-action 'self'`. `style-src` ima `'unsafe-inline'` zbog `style` atributa. Novi vanjski izvor neće raditi dok se ne doda u CSP — i u `public/_headers`.
- Zaštita od prikaza u tuđem okviru: `public/frame-guard.js` (vanjska datoteka jer CSP ne dopušta inline skripte). Prava zaglavlja (`X-Frame-Options`, HSTS…) pripremljena su u `public/_headers` i stupaju na snagu tek na Cloudflare Pages.
- Fontovi su lokalni (`public/fonts/`); stranica ne učitava ništa s tuđih poslužitelja. `img-src 'self' data:` — vanjska slika iz CMS-a neće se učitati (namjerno; tvrdnja u Pravilima privatnosti).
- **Referrer:** `<meta name="referrer" content="same-origin">` (i `Referrer-Policy: same-origin` u `_headers`) — vanjske stranice ne dobivaju adresu s koje posjetitelj dolazi; temelj tvrdnje u Pravilima privatnosti. `/admin` (`admin.astro`) ne koristi `Base.astro`: ima vlastiti referrer meta, nema CSP i ima inline preusmjeravanje.
- Kanonski URL, `og:url`, schema.org `url` i `sitemap.xml` grade se iz `SITE_URL` + `BASE_PATH`; stranice s `noindex` (404) nemaju canonical.
- Grana `main`: zabranjeno brisanje i prepisivanje povijesti, pravilo vrijedi i za administratore. Pull request nije obavezan — CMS mora moći spremati izravno.
- GitHub Actions: dopuštene samo GitHubove akcije i `withastro/action` (+ alati koje ona interno koristi), sve vezane na SHA commita; zadana prava workflowa `read`. Nova akcija traži i dopunu popisa dopuštenih (Settings → Actions → General).
- Repozitorij: secret scanning s blokadom pri pushu, Dependabot upozorenja i sigurnosna ažuriranja, privatno prijavljivanje ranjivosti; Issues, Projects i Wiki isključeni.
- Okruženje `github-pages`: objava samo s grane `main`; ni administratori ne mogu zaobići pravilo.
- Organizacija: obavezna dvostruka provjera prijave (2FA; bez „samo sigurne metode“ jer jedan član ima SMS kao rezervu); članovi ne mogu brisati repozitorije ni mijenjati im vidljivost; novi repozitoriji automatski dobivaju Dependabot, graf ovisnosti i secret scanning s blokadom; članovi ne mogu stvarati repozitorije. Grane spojenih PR-ova brišu se same.
- Dependabot: tjedni prijedlozi za npm i GitHub Actions (`.github/dependabot.yml`). Prije spajanja mora proći `npm ci && npm run build`.
- `npm audit`: 0 ranjivosti (15.12.2026.). `package.json` → `overrides`: `css-what` ^8.1.0 (ranjivost u alatu za izgradnju: astro → svgo → css-select → css-what; izlaz izgradnje istovjetan). Maknuti kad Astro/svgo sami pređu na ispravljenu inačicu (`npm ls css-what`).
- Sken 15.12.2026.: povijest gita bez tajni; u repou nema `.env`/ključeva/arhiva; izgradnja bez source mapa i oznake generatora; izvorne datoteke (`.git`, `package.json`, `src/`, `.pages.yml`) na stranici vraćaju 404; slike bez EXIF/GPS podataka.

## 8. Nadzor i rezervna kopija

- `monitor.yml`: provjerava naslovnicu (HTTP 200 i očekivani tekst), `/novosti/`, CSS, JS, font, sitemap i certifikat. Pokreće se nakon svake objave (`workflow_run`) i po rasporedu (`7,37 * * * *`). Zakazana pokretanja ovdje rade (24 do 15.12.2026.; na AUDIO-u nisu), ali GitHub ih zna preskočiti ili odgoditi, pa za stalni nadzor na domeni treba i vanjski servis (UptimeRobot).
- `mirror.yml`: gura cijeli repozitorij na drugu Git platformu nakon svakog pusha i tjedno. Preskače se dok nisu postavljeni secret `MIRROR_TOKEN` te varijable `MIRROR_USER` i `MIRROR_URL` (adresa bez `https://`).
- Vraćanje od nule: klonirati → `npm ci` → `npm run build` → objaviti `dist/` na bilo kojem hostingu za statične stranice. **Provjereno 15.12.2026.:** svježi klon + izgradnja = 22/22 datoteke istovjetne živoj stranici.

## 9. Pravila rada

- Svaka promjena koda upisuje se u `CHANGELOG.md`, najnovije na vrhu.
- Prije rada uvijek `git pull --rebase` (CMS commita izravno na `main`).
- Sadržaj se ne izmišlja: tekstovi, usluge, radno vrijeme i imena dolaze od ordinacije.
- Nakon svake objave provjeriti živu stranicu, i na mobitelu.

## 10. Otvoreno (stanje 16. 12. 2026.)

| Što | Ovisi o |
|---|---|
| Vlasnica ordinacije kao *Owner* organizacije; kontaktna adresa organizacije | ordinacija |
| Stara WordPress stranica (6.7.12) na istom poslužitelju kao pošta; otkriva korisničko ime administratora | ordinacija / hosting: do prelaska ažurirati WordPress, jaka lozinka + 2FA za prijavu; **nakon prelaska domene** napraviti kopiju (datoteke + baza) i obrisati WordPress — isti postupak kao na AUDIO-u. Pošta se ne dira |
| DMARC `p=none` bez izvještaja (`rua`); SPF `~all` | ordinacija / hosting — kao na AUDIO-u: prvo `rua`, nakon nekoliko tjedana `p=quarantine` |
| Fotografije tima | ordinacija |
| Točan položaj kućnog broja 7 na karti (OpenStreetMap nema kućne brojeve za Božidarevićevu; oznaka je približna) | potvrda ordinacije |
| Impressum: broj upisa u Nacionalni registar (i/ili rješenje KLASA/URBROJ), OIB / PDV status | ordinacija (ZET čl. 6.) |
| Poštanski broj adrese | ordinacija (OSM daje 10142 — nepotvrđeno) |
| Službenik za zaštitu podataka: zapisana procjena (da/ne) | ordinacija (GDPR čl. 37.; tri doktorice = siva zona) |
| Pružatelj e-pošte (tvrtka, gdje su poslužitelji), rok brisanja upita | ordinacija |
| Nazivi kategorija usluga koji se podudaraju sa specijalizacijama; „vrhunskim materijalima“ | ordinacija (Pravilnik HKDM čl. 8., Kodeks čl. 45.) |
| Pravne osnove za pacijente HZZO-a — potvrda pravnika | ordinacija |
| Prelazak domene (vidi odjeljak 2 — pošta!), Cloudflare, repozitorij privatan | ordinacija; Cloudflare račun |
| Kopija izvan GitHuba, vanjski nadzor | računi ordinacije |

Ovaj odjeljak se pri završetku projekta zamjenjuje konačnim stanjem.

### Robusnost unosa (novosti)

Polje `kategorija` više se ne prikazuje ni ne nudi u CMS-u (na karticama i u traci stoji samo datum); stari unosi s njim i dalje prolaze (shema ga prihvaća i zanemaruje).

**Prazna polja iz CMS-a.** Pages CMS pri spremanju izostavlja prazna polja i prazne liste (ne sprema `""`/`[]`). Zato kod za podatke iz `src/data/*.json` koristi zadane vrijednosti (`?? ''`, `?? []`: podnaslov, kategorije, stavke, članovi tima, radno vrijeme i pojedino vrijeme); provjereno izgradnjom bez svakog od tih polja. Kontakt podaci (naziv, adresa, telefon, e-mail, dan i vrijeme) u `.pages.yml` su obavezni (`required: true`) jer ih traži Impressum (ZET čl. 6.).

**Rich-text oznake koje Markdoc ne prikazuje.** `markdoc.config.mjs` uklanja `<u>…</u>` (gumb „Underline“ u uređivaču; tekst ostaje) i oznake okvira `[!NOTE]`/`[!TIP]`/`[!IMPORTANT]`/`[!WARNING]`/`[!CAUTION]` (citat ostaje) — inače bi se ispisale kao tekst.

**Bez JavaScripta.** `frame-guard.js` (u `<head>`) postavlja klasu `js` na `<html>`; elementi `.rv` skrivaju se radi pojavljivanja pri scrollu samo pod `.js`, pa je bez JS-a (ili ako `site.js` ne stigne) sav sadržaj vidljiv.

Shema u `src/content.config.ts` prihvaća sve što Pages CMS može spremiti: prazni ili izostavljeni `date`, `summary`, `istaknuto`, `ikona`, `coverImage`, `coverPotpis`, `coverAlt` vraćaju se na zadano; nepoznata ili prazna `tema`/`boja` (`.catch`) postaju `standardna`/`automatska`, pa stari ili ručno pokvaren unos ne ruši izgradnju. Provjereno probnim objavama: bez datuma i sažetka, tijelo koje počinje podnaslovom, slikom, popisom ili citatom, tablica, prazno tijelo, emoji, `&`/`<`/navodnici u naslovu, neprelomiva duga riječ (naslovi imaju `hyphens:manual` — bez rastavljanja crticom — i `overflow-wrap:break-word`, koji lomi samo riječ širu od cijelog reda). Kartice u Novostima: u dva stupca sličica stoji gore desno, a naslov ide ispod nje punom širinom (stupci `minmax(0,1fr)` — ništa ne izlazi iz okvira).

### Izgled članka (novosti)

`src/pages/novosti/[slug].astro` + odjeljak „članak“ u `public/style.css`. Zaglavlje: obojena podloga (žuta; inače boja iz polja `boja` ili boja teme, na tamnoj podlozi bijeli tekst), poveznica „← Sve novosti“, naslov (Playfair), sažetak kao kurzivni podnaslov (samo ako ne ponavlja prvi odlomak), datum riječima. Desno ikona usluge, odnosno pločice teme 2×2 (okomito centrirane; ispod 1280 px red od četiri pločice u razini poveznice). Naslovna slika (`coverImage`) je „lead“ fotografija `figure.art-lead` između zaglavlja i tijela: šira od stupca (do 72rem), 16:9, preklapa zaglavlje za `--prekl` (zaglavlje tada ima klasu `ima-sliku` i veći donji razmak; pločice/ikona se pomiču iznad preklopa samo iznad 1280 px); ispod je `figcaption` iz polja `coverPotpis`; `alt` slike je polje `coverAlt` (prazno = ukrasna slika). Na mobitelu (≤600 px) `--prekl:0`, slika od ruba do ruba u 3:2. Naslovna slika ima `fetchpriority="high"` i `<link rel="preload">` u `<head>` (imenovani slot `head` u `Base.astro`) da se pojavi zajedno sa stranicom. Tekst: stupac 46rem, `--text-serif` (Source Serif 4). Inicijal prvog odlomka (`::first-letter`, `initial-letter` uz rezervu `float`): 4 retka, ili 2 za kratak prvi odlomak (`ini-2`); `ini-navod` kad odlomak počinje navodnikom. Citat (`>`) kao žuta pločica koja izlazi iz stupca, s kvadratnom pločicom-navodnikom (SVG) u kutu (plava, ili `--nav` teme; inicijal: `--ini` teme), kraj teksta označen malim kvadratom. Markdoc omata tijelo u `<article>`, pa selektori ciljaju `:where(.clanak, .clanak > article) > p`.

## Pravila privatnosti — činjenice na kojima tekst počiva

Tekst na `/privatnost/` (zadnja izmjena 18. 12. 2026.: zaseban odjeljak „Pravo na prigovor“ prema čl. 21. st. 4. GDPR-a; izjava iz čl. 13. st. 2. (e) i za pacijente) opisuje stanje provjereno u kodu i izgrađenoj stranici. **Ako se išta od ovoga promijeni, tekst se mora ažurirati istodobno.**

| Tvrdnja u tekstu | Na čemu se temelji |
|---|---|
| Nema kolačića ni lokalne pohrane | Nema `document.cookie`, `localStorage`, `sessionStorage` u `site.js`; poslužitelj ne postavlja kolačiće |
| Nema analitike / vanjskih resursa | CSP `default-src 'self'`, `img-src 'self' data:`; fontovi u `public/fonts/`; karta je SVG ugrađen u HTML (`index.astro`, `karta.svg?raw` + `set:html`, OSM podaci) |
| Nema obrazaca | Nema `<form>` ni na jednoj stranici |
| GitHub bilježi IP-adrese | GitHub Pages dokumentacija („What is GitHub Pages?“ → „Data collection“: IP-adresa se bilježi i pohranjuje radi sigurnosti, bez obzira na prijavu); točan rok nije naveden |
| Voditelj obrade zapisa: GitHub, Inc. ili GitHub B.V.; rok „ovisi o svrsi i zakonskim obvezama“ | GitHub General Privacy Statement (na snazi od 27. 4. 2026.) |
| CDN Fastly | GitHub Subprocessors („Fastly — Content delivery service — United States“) + zaglavlja odgovora `Via: 1.1 varnish`, `X-Fastly-Request-ID` |
| Preglednik ne šalje adresu stranice vanjskim stranicama | `<meta name="referrer" content="same-origin">` u `Base.astro` i `admin.astro`; `Referrer-Policy: same-origin` u `public/_headers` |
| Rok čuvanja dentalne dokumentacije 10 godina, uvid u dokumentaciju | Zakon o dentalnoj medicini čl. 29. st. 4. i 5. |
| Profesionalna tajna svih radnika | Zakon o dentalnoj medicini čl. 27.; Zakon o zdravstvenoj zaštiti čl. 163. |
| Nacionalni registar pružatelja zdravstvene zaštite (HZJZ) | Zakon o zdravstvenoj zaštiti čl. 42. |
| Nadzor: zdravstvena inspekcija Ministarstva; Komora; HZZO | ZZZ čl. 203. i 204.; ZDM čl. 57.; Zakon o obveznom zdravstvenom osiguranju čl. 94. |
| Pravne osnove za pacijente (čl. 6. st. 1. (b) i (c) + čl. 9. st. 2. (h) i st. 3.) | Uobičajeno tumačenje; **preporuka da ga ordinacija potvrdi s pravnikom** (osobito osnovu za pacijente HZZO-a) |
| Pružatelj e-pošte (bez imena) | MX `pausekdental.hr` → stari hosting (vidi §2); ime se ne navodi jer se hosting mijenja |
| Google Karte samo na klik | Poveznica `google.com/maps/dir/…`, ništa se ne učitava unaprijed |
| Nadzorno tijelo | AZOP, Ulica Metela Ožegovića 16, 10000 Zagreb, 01 4609 000, azop@azop.hr — prema azop.hr/kontakt (provjereno 16. 12. 2026.; stari podatak „Selska cesta 136“ više ne vrijedi) |
| Prijenos izvan EU-a (GitHub) | GitHub General Privacy Statement (na snazi od 27. 4. 2026.): standardne ugovorne klauzule EK i EU-U.S. Data Privacy Framework |

Pri prelasku na Cloudflare Pages: zamijeniti odlomak „Posjet stranici i poslužitelj“ (Cloudflare, Inc. kao izvršitelj obrade; zapisi o posjetima). Ako se doda Cloudflare Web Analytics, obrazac, naručivanje ili ugrađeni sadržaj — dopuniti tekst.

**Provjera usklađenosti 16. 12. 2026. (druga, potpuna provjera iz primarnih izvora):**

| Propis | Stanje | Izvor |
|---|---|---|
| GDPR čl. 12. i 13. | Svi obvezni elementi u `/privatnost/` (identitet i kontakt, svrhe i osnove, legitimni interes, primatelji, prijenos izvan EU-a s mehanizmom, kriteriji čuvanja, prava, rokovi, pritužba, posljedice nedavanja podataka, automatizirano odlučivanje) | Uredba (EU) 2016/679 |
| GDPR čl. 37. (službenik za zaštitu podataka) | Ne navodi se. WP243 (prilog) navodi obradu podataka pacijenata „pojedinog liječnika“ kao primjer obrade koja **nije** velikog opsega; ordinacija ima tri doktorice, što je siva zona → ordinacija treba sama procijeniti i zapisati procjenu (preporuka WP243) | WP243 rev.01; GDPR uvodna izjava 91 |
| ZEK čl. 43. st. 4. (kolačići: pohrana na uređaju samo uz privolu) | Ne primjenjuje se — nema kolačića ni pohrane (provjereno na živoj stranici: nema `Set-Cookie`) | NN 76/22, 14/24, 45/26 |
| ZET čl. 6. (impressum) | `/impressum/`: naziv, sjedište, kontakt s e-poštom, komora, profesionalni naziv, pravila struke, nadzorna tijela. **Nedostaje:** broj upisa u registar (rješenje Ministarstva zdravstva) i porezni broj ako je obveznik PDV-a — dodaje ordinacija | NN 173/03 … 67/25 |
| ZET čl. 7. (popusti) | Uz temu „Popust“ uvjeti moraju biti jasno navedeni u tekstu (u uputama) | isto |
| Zakon o zdravstvenoj zaštiti | čl. 50. rješenje Ministarstva; čl. 53. naziv s imenom, adresom, djelatnošću i radnim vremenom (sve na stranici); čl. 68. reklamiranje protivno aktu Komore = razlog za oduzimanje odobrenja | NN 100/18 … 102/25 |
| Zakon o dentalnoj medicini | čl. 20. oglašavanje propisuje Komora; čl. 37. obvezno članstvo u HKDM; čl. 57. i 64. stručni nadzor Komore, zdravstvena inspekcija Ministarstva; čl. 35. cjenik se ističe u ordinaciji (nije obveza na webu) | NN 121/03, 117/08, 120/09, 46/21 |
| Kodeks dentalne etike (NN 67/2019) čl. 18., 45.–47.; Pravilnik HKDM o oglašavanju (2019) čl. 8.–10. | Web ne treba dopusnicu Komore; sadržaj bez jamstava kvalitete i obmanjujućih prikaza (Pravilnik čl. 9., Kodeks čl. 45.), bez svjedočanstava pacijenata i bez prezentacija pacijenata radi promocije (Kodeks čl. 47., čl. 18.); fotografija usne šupljine samo uz pisanu suglasnost i bez identiteta pacijenta (čl. 47. st. 2.); samo odobreni naziv „dr. med. dent.“ | NN 67/2019; hkdm.hr |
| Zakon o zahtjevima za pristupačnost proizvoda i usluga (NN 89/25, 114/26) | Ne primjenjuje se: informativna stranica nije „usluga e-trgovine“ (definicija u čl. 5.), dentalne usluge nisu na popisu (čl. 3.), a mikro subjekti koji pružaju usluge izuzeti su (čl. 4. st. 2.). **Ako se uvede online naručivanje s ugovorom na daljinu — ponovno procijeniti** | NN 89/25, 114/26 |
| OpenStreetMap (ODbL) | Poveznica „© OpenStreetMap“ uz kartu vodi na openstreetmap.org/copyright (izvan poveznice na Google Karte); puna atribucija s licencom u `/impressum/` | OSMF Attribution Guidelines (2021) |
| CSP `img-src 'self' data:` | Slike samo s iste stranice (16. 12. 2026.; prije `https:`), da tvrdnja „ne učitava sadržaj s vanjskih poslužitelja“ ne može postati netočna lijepljenjem vanjske slike u CMS. Isto u `public/_headers`. | — |
| Nazivi kategorija usluga (otvoreno) | „Restaurativna stomatologija i endodoncija“, „Parodontologija“, „Protetika“, „Oralna kirurgija“ podudaraju se s nazivima specijalizacija; Pravilnik HKDM čl. 8. zabranjuje reklamiranje rada koji „ulazi u područje rada drugih specijalnosti“, a Kodeks čl. 45. „materijalno pogrešno prikazivanje činjenica“. Ako nijedna doktorica nema tu specijalizaciju, preporuka je preimenovati (npr. „Ispuni i liječenje korijenskih kanala“, „Liječenje desni“, „Krunice, mostovi i proteze“, „Vađenje zuba i manji kirurški zahvati“) — odluka ordinacije. Isto za „vrhunskim materijalima“ (Kodeks čl. 45.: usluge prikazane kao „kvalitetnije od drugih članova Komore“). | Pravilnik HKDM 2019; Kodeks NN 67/2019 |
| Poštanski broj (otvoreno) | Nije dodan: OSM/Nominatim daje 10142, što nije potvrđeno; ordinacija potvrđuje točan broj (posta.hr) | — |
