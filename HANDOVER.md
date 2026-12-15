# Primopredaja — web stranica Paušek Dental

Ovaj dokument služi tome da ordinacija dentalne medicine dr. med. dent. Đurđice Paušek može samostalno održavati stranicu ili je predati bilo kojem drugom izvođaču, bez ovisnosti o osobi koja ju je izradila.

**Stanje na dan:** 15. prosinca 2026. Stranica je na probnoj adresi https://pausek-dental.github.io/website/; domena `pausekdental.hr` još vodi na staru stranicu.

## 1. Vlasništvo

- Kod, sadržaj i povijest promjena nalaze se u GitHub organizaciji **`pausek-dental`**, repozitorij **`website`**.
- Vlasništvo koda uređuje datoteka [`LICENSE`](LICENSE).
- **Trenutačno:** organizaciju je otvorio izvođač i jedini je vlasnik (*Owner*); dr. Drago Paušek je član. **Predviđeno:** vlasnica ordinacije (ili osoba koju ordinacija odredi) postaje *Owner*; izvođač ostaje član radi održavanja, a ordinacija ga može ukloniti u bilo kojem trenutku (organizacija → People).
- Kontaktna adresa organizacije na GitHubu je zasad izvođačeva; pri predaji vlasništva promijeniti je u adresu ordinacije (organizacija → Settings → General).

## 2. Od čega se sustav sastoji

| Dio | Gdje je | Tko ima pristup | Trošak |
|---|---|---|---|
| Kod i sadržaj | GitHub, ova organizacija | vlasnici organizacije | 0 € |
| Hosting stranice | GitHub Pages | isto | 0 € |
| Uređivanje sadržaja | Pages CMS (app.pagescms.org), prijava GitHub računom | članovi organizacije | 0 € |
| Domena `pausekdental.hr` | registar .hr domena | ordinacija | prema registru |
| DNS zona | sadašnji hosting (`dns1.cdn.hr`, `dns2.cdn.hr`) | ordinacija | u sklopu hostinga |
| E-pošta `@pausekdental.hr` | poslužitelj stare stranice — **nije dio ove stranice** | ordinacija | prema pružatelju |

Stranica ne koristi bazu podataka, nema obrazac, ne sprema podatke o pacijentima i ne postavlja kolačiće.

## 3. Svakodnevni rad

- **Promjena sadržaja:** adresa stranice + `/admin` → prijava → uredi → spremi. Objava je automatska (oko 1 minute). Upute sa slikama: [`upute/upute-za-uredjivanje.pdf`](upute/upute-za-uredjivanje.pdf). Pregled sustava: [`upute/infrastruktura.pdf`](upute/infrastruktura.pdf). Tehnička dokumentacija za novog izvođača: [`upute/tehnicka-dokumentacija.md`](upute/tehnicka-dokumentacija.md).
- **Što se ne može kroz CMS** (traži izmjenu koda): izgled, nazivi odjeljaka, karta, tekst za tražilice.
- **Svaka promjena koda** upisuje se u [`CHANGELOG.md`](CHANGELOG.md).

## 4. Redovito održavanje

| Koliko često | Što |
|---|---|
| Kad stigne e-mail s GitHuba | Pogledati Dependabot prijedlog ažuriranja; spojiti ako izgradnja prolazi |
| Kad stigne alarm nadzora | Otvoriti stranicu; ako ne radi → odjeljak 6 |
| Tromjesečno | Provjeriti tko ima pristup organizaciji; probno izgraditi stranicu iz svježe kopije (odjeljak 5) |
| Godišnje | Provjeriti obnovu domene `pausekdental.hr`; obnoviti datum u `public/.well-known/security.txt` |

## 5. Rezervna kopija i vraćanje

- Cijela stranica (kod + sav sadržaj iz CMS-a + slike) je u repozitoriju; svaka promjena ostaje u povijesti i može se vratiti.
- Dodatna kopija izvan GitHuba: workflow `mirror.yml` (aktivan kad su postavljeni `MIRROR_TOKEN`, `MIRROR_USER`, `MIRROR_URL`).
- **Vraćanje od nule:** klonirati repozitorij (ili kopiju) → `npm ci` → `npm run build` → sadržaj mape `dist/` objaviti na bilo kojem hostingu za statične stranice. Provjereno 15.12.2026.: svježa izgradnja daje stranicu istovjetnu živoj.
- **Vraćanje jedne pogrešne izmjene:** na GitHubu otvoriti commit → *Revert* → stranica se sama ponovno objavi.

## 6. Kad nešto pođe po zlu

| Što se dogodilo | Prvi korak |
|---|---|
| Stranica ne radi | https://www.githubstatus.com — ako je GitHub u kvaru, pričekati. Inače: repozitorij → Actions → zadnja objava; ako je crvena, *Revert* zadnjeg commita |
| Na stranici je sadržaj koji nitko od nas nije stavio | Odmah promijeniti lozinke GitHub računa svih vlasnika; repozitorij → Commits → pronaći i vratiti (*Revert*) nepoznate izmjene; organizacija → People → ukloniti nepoznate članove |
| Domena istječe / istekla | Odmah obnoviti kod registra .hr domena — istek ruši i stranicu i e-poštu |
| Izgubljen pristup GitHub računu | Kodovi za oporavak (*recovery codes*) spremljeni pri uključivanju dvostruke provjere; drugi vlasnik može vratiti pristup organizaciji |

## 7. Predaja drugom izvođaču

1. Organizacija → People → pozvati novog izvođača (uloga *Member* s pravom pisanja na repozitorij ili *Owner*).
2. Uputiti ga na `upute/tehnicka-dokumentacija.md`, `README.md`, ovaj dokument i `CHANGELOG.md` — sadrže sve potrebno.
3. Ukloniti prethodnog izvođača iz organizacije.

Nije potrebno ništa seliti: organizacija, repozitorij i domena ostaju isti, pa stranica radi bez prekida.

## 8. Računi koje ordinacija mora čuvati

- GitHub račun vlasnika organizacije (s dvostrukom provjerom i spremljenim kodovima za oporavak)
- pristup registraciji domene `pausekdental.hr`
- pristup hostingu e-pošte i DNS zoni
- (kad se uvedu) računi za rezervnu kopiju i vanjski nadzor — popis se dopunjuje ovdje
