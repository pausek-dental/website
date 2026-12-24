# Changelog — pausekdental.hr

Kronološki popis svih promjena na web stranici **Ordinacije dentalne medicine dr. med. dent. Đurđica Paušek**.
**Najnovije je na vrhu.**

> ⚠️ **PRAVILO: svaka nova promjena MORA se dopisati ovdje** — kratki opis riječima, pod današnjim datumom, najnovije na vrhu.

---

## 2026-12-24 — Astro 7.5.0 → 7.5.2 (Dependabot PR #2)
- Tehnička nadogradnja alata za izgradnju stranice. Prije spajanja provjereno: svi paketi iz službenog npm registra; izgradnja prolazi; izgled i sadržaj svih stranica istovjetni sadašnjima. Na stranici se ništa ne mijenja.
- `npm audit` pokazuje 5 upozorenja (paket `domutils`, koristi ga samo alat za obradu SVG-a pri izgradnji). Ista su bila i prije nadogradnje; ne tiču se posjetitelja stranice.
- **Popravljeno istog dana — svih 6 GitHubovih sigurnosnih upozorenja** (2 visoka, 4 umjerena; sva za `domutils` ≤ 4.0.2). Ranjivu verziju povlačio je `css-select@6` (preko `svgo` → `astro`). U `package.json` → `overrides` dodano `"css-select": "^7.0.0"`, kao ranije `css-what`; `css-select@7` koristi ispravljeni `domutils@4.1.1`. Provjereno: `npm audit` 0 upozorenja; SVGO s CSS selektorima radi ispravno (izravan test); izgrađena stranica bajt po bajt istovjetna onoj bez promjene (24 datoteke). Kad Astro/svgo službeno prijeđu na `css-select@7`, ovaj override se može maknuti.

## 2026-12-22 — Karta na mobitelu: nogometaš premješten, pa maknut; žirafa pomaknuta
- **Žirafa na mobitelu više nije odrezana** (Rokov zahtjev): na uskim mobitelima (360 px, 320 px) bila je odsječena na desnom rubu karte. Sada je malo manja i pomaknuta ulijevo, a noge su i dalje u zelenilu Maksimira, desno od Bukovačke. Provjereno na 320, 360 i 393 px. Na računalu žirafa nepromijenjena.
- **Maknut s mobitela** (Rokova odluka): na mobitelu stadion nije na karti, pa nogometaša tamo više nema. Na računalu ostaje na terenu stadiona. Natpis Klovićeva vraćen na prijašnje mjesto.
- Na mobitelu je nogometaš stajao na raskrižju dviju velikih cesta, s loptom gotovo na desnom rubu karte (Rokova primjedba sa snimkom s iPhonea 16). Premješten je na mirni blok između Klovićeve i Bukovačke: sad je cijeli unutar karte i i dalje okrenut prema stadionu. Natpis Klovićeva sam se pomaknuo da ga ne prekriva. Na računalu je nogometaš nepromijenjen.

## 2026-12-21 — Pastelna verzija objavljena (grana `pastelna-verzija` spojena u `main`)
- Na Rokov zahtjev sve s grane `pastelna-verzija` ide na javnu stranicu: izmjene iz e-maila ordinacije (zamjena rečenica O ordinaciji / O timu, nova čestitka s fotografijom kuglica), pastelna paleta uz isti raspored, uređen prikaz članka na računalu, traka najnovije novosti od ruba do ruba, nogometaš s loptom kod Maksimira na karti. Pojedinosti u unosima ispod.
- Spojeno tako da `main` dobije točno stanje grane: povrat od 18. 12. (unos „Današnje izmjene vraćene“) ne briše ništa s grane.

## 2026-12-18 — Grana `pastelna-verzija`: isti raspored, pastelna paleta (zamjenjuje unos ispod)
- **Karta: nogometaš kod Stadiona Maksimir** (Rokov zahtjev): prirodna tamna silueta nogometaša u udarcu (21. 12. smanjena) i prava nogometna lopta pred stopalom: crni peterokut u sredini, rubni peterokuti i šavovi šesterokuta, kao klasična lopta. Obris je iscrtan iz slike s licencom **CC0** („Soccer player silhouette“, rawpixel.com, pronađeno preko Openversea); izvor je naveden u `scripts/karta/README.md`. Ruke i noge sa slike su zadržane, bijele linije detalja popunjene, a silueta zrcaljena da puca prema stadionu. Na računalu stoji na terenu stadiona, na mobitelu na istočnom rubu karte. Natpis „Stadion Maksimir“ maknut. Četvrta verzija; prve tri, ručno sastavljene figure, Rok je odbio kao neprirodne.
- **Traka najnovije novosti na naslovnici od ruba do ruba** (Rokov zahtjev): bez bočnih margina; tekst u traci počinje u ravnini s logom, pločice uz desni rub ekrana; na mobitelu također puna širina (`NovostTraka.astro`). Zaglavlje u pastelnoj paleti opet potpuno neprozirno.
- **Jači kontrast palete** (Rokov zahtjev): plava `#6FA6E2`, roza `#EF8FAE` / svijetla `#F5B9CA`, bež `#E2C596`, zelena `#78C99F`, podloga `#F7F0E4` / `#EADCC5`. Tamni tekst na svim plohama 6,5–10 : 1; sporedni sivi tekst na plavoj/rozoj/zelenoj zamijenjen tamnim (inače < 4,5 : 1).
- **Članak na računalu (Rokova primjedba „loše formatirano“):** prije su postojala tri poravnanja (logo na rubu, naslov i tekst u centriranom stupcu, fotografija treće širine) i pločice „u zraku“. Sada su naslov, fotografija i tekst poravnati s logom (rub stranice), fotografija ide punom širinom stupca stranice (omjer 2 : 1), a pločice/ikona stoje gore desno u ravnini s „← Sve novosti“ (`style.css`, min-width 601 px; mobitel nepromijenjen).
- Na Rokov zahtjev: **raspored ostaje isti kao na izvornoj stranici**, mijenja se samo paleta. Naslovnica vraćena na izvorni raspored; `public/pastel.css` sada samo zamjenjuje boje: kobaltna → pastelno plava, koraljna → pastelno roza, žuta → bež, mint → pastelno zelena, krem/bijela podloga. Boje su zasićene (ne izblijeđene), a tamnoplava i dalje nosi tekst, gumbe, podnožje i tamne pločice. Na plavoj je tekst taman; poveznice tamnija plava (6,4 : 1). Logo u pastelnim tonovima.

## 2026-12-18 — Grana `pastelna-verzija`: nova pastelna verzija (nije spojeno u `main`)
- Pastel je na ovoj grani glavni dizajn (više nema kopije na `/pastel/`). Novi vizualni jezik, ne izblijeđene boje: pastelno **zelena** (vodeća), **plava**, **roza**, **bež** i **bijela** kao pune plohe; lukovi, krugovi i zaobljene kartice; naslovi u Source Serifu 4 (tanji, mekši) umjesto Playfaira; logo u pastelnim tonovima.
- Čestitka: nova naslovna fotografija `public/images/novosti/bozicne-kuglice.jpg` (ručno oslikane kuglice, Beč; Alisa Anton, Unsplash — preuzeto s Wikimedia Commonsa, licenca **CC0**, 1920 × 1280). Potpis „Foto: Alisa Anton / Unsplash“.
- Naslovnica, novi raspored: oznaka „Ordinacija dentalne medicine · Zagreb“; niz činjenica (1994. · HZZO · adresa); mozaik zubi kao krugovi u zelenom luku; usluge kao četiri lučna stupca; tim u krugovima; O ordinaciji na bež plohi (tekst lijevo, zubni luk desno); **kontakt i karta u istom odjeljku** (zelena kartica + karta); zeleno podnožje. Sadržaj i CMS polja nepromijenjeni.

## 2026-12-18 — Današnje izmjene vraćene (stanje od jutros)
- Na Rokov zahtjev objavljena stranica vraćena je na stanje nakon kruga 10 (commit `e8404f4`). Izmjene iz e-maila ordinacije (zamjena rečenica, nova čestitka), popravak kartica novosti i pastelna kopija premješteni su na granu **`pastelna-verzija`**, na kojoj se razvija nova pastelna verzija; ne spaja se u `main` bez odluke.

## 2026-12-18 — Izmjene na zahtjev ordinacije (e-mail nakon sastanka)
- **Pastelna verzija, razrađena („Meko“):** bijela podloga i bež pojasevi; usluge, karta, kontakt, novosti i traka čestitke kao zaobljene kartice s razmacima (umjesto ploha od ruba do ruba); gumbi „pilule“ u pastelno plavoj s tamnim tekstom; mozaik s razmakom i zaobljenim pločicama; logo u pastelnim tonovima; mekano bež podnožje. Samo `public/pastel.css`, sadržaj i CMS nepromijenjeni.
- **Pastelna verzija za usporedbu** (zahtjev 3): cijela stranica u pastelnim bojama (zelena, plava, roza, bež, bijela) na `/pastel/` (staging: https://pausek-dental.github.io/website/pastel/). Izvorna stranica nepromijenjena. Boje u `public/pastel.css` (tekst tamnoplav, gumbi i poveznice u prigušenoj plavoj, kontrast provjeren ≥ 4,5 : 1); blagdanska tema omekšana. Kopija je `noindex`, s oznakom „Prijedlog: pastelne boje · Usporedi s izvornom“. Gradi je `scripts/pastel-build.mjs` (vidi tehničku dokumentaciju, odj. 6).
- **O ordinaciji / Tim:** zamijenjene rečenice. „Svakom pacijentu pristupamo individualno…“ sada je prva rečenica odjeljka O ordinaciji, a „Naš dentalni tim kontinuirano se usavršava…“ uvod je odjeljka Tim.
- **Čestitka** (`novosti/sretni-blagdani`): novi tekst ordinacije, potpis „Ordinacija Đurđica Paušek“, naslov „Sretni blagdani“, sažetak „Božićna i novogodišnja čestitka naše ordinacije.“ (stari sažetak ponavljao bi tekst). Nakon pozdrava s zarezom tekst se nastavlja malim slovom (pravopis).
- **Članak:** prvi odlomak koji je samo kratak pozdrav („Dragi pacijenti,“) ne dobiva veliki inicijal (klasa `ini-bez`).
- **Popis novosti:** zadnja kartica koja bi ostala sama u retku sada ide punom širinom (klasa `siroka`), bez prazne rupe desno i praznine unutar kartice.
- **Zaglavlje:** potpuno neprozirno (prije 97 %, pa se pri pomicanju kroz njega nazirao sadržaj).

## 2026-12-18 — Revizija, krug 10 (dvije neovisne provjere)
- **CMS: brisanje neobaveznog polja rušilo je objavu.** Pages CMS prazna polja ne sprema, a kod ih je očekivao (tekst ispod naslova, usluge u kategoriji, članovi tima, radno vrijeme…). Kod sada podnosi prazna polja (provjereno izgradnjom bez svakog od njih); kontakt podaci i redci radnog vremena u CMS-u su obavezni.
- **Gumb „Underline“ u uređivaču** ispisivao je na stranici `<u>…</u>`; sada se podcrta uklanja, tekst ostaje (`markdoc.config.mjs`). Isto za oznake okvira `[!NOTE]` i sl.
- **Bez JavaScripta** je velik dio naslovnice bio nevidljiv (usluge, tim, kontakt); sada se sadržaj skriva radi animacije pojavljivanja samo kad JavaScript radi.
- Pravila privatnosti (izmjena 18. 12. 2026.): zaseban, istaknut odjeljak „Pravo na prigovor“ (GDPR čl. 21. st. 4.); za pacijente izjava je li davanje podataka uvjet (čl. 13. st. 2. t. (e)).
- Novo polje u CMS-u: **Opis slike za slijepe** (za naslovnu sliku koja nosi informaciju).
- Skok na odjeljak (npr. `#pravo-na-prigovor`) više ne skriva naslov ispod zaglavlja; glatko pomicanje isključeno uz postavku „smanji pokrete“.
- Upute i dokumentacija: ZET čl. 7. traži jasne uvjete akcije (trajanje je preporuka); pravila Komore u tehničkoj dokumentaciji točno prema izvorima; ponašanje adrese novosti pri promjeni naslova; naziv ordinacije u README-u.

## 2026-12-17 — Revizija, krug 9
- Ponovna nezavisna provjera bez pogrešaka (uz axe-core na 1280/390/320 px i probnu izgradnju sa svih 6 tema i 9 boja).
- Upute za urednike (pravila Komore): tekst usklađen s doslovnim Kodeksom (NN 67/2019) — čl. 47. zabranjuje prezentacije pacijenata (make over, nagradne igre) kojima se medicinska dokumentacija iznosi u javnost radi promocije, čl. 18. marketinško iznošenje profesionalne tajne ni uz pristanak; „bez prije/poslije“ sada je jasno navedeno kao preporuka koja iz toga slijedi.
- Poveznica na karti: naziv za čitače zaslona istim redom kao vidljivi tekst.

## 2026-12-17 — Revizija, krug 8 (završni)
- Nezavisna provjera bez ijedne pogreške: službeni hrvatski tekst GDPR-a (Ured za publikacije EU), Pravilnik HKDM o oglašavanju (čl. 8.–10.) i Kodeks dentalne etike (čl. 45.–47.), svi citirani zakoni, AZOP, Ministarstvo zdravstva, izvori GitHuba; konfiguracija, poveznice, SEO, pristupačnost (axe-core WCAG 2.1 A/AA na 1400 i 390 px bez grešaka, kontrast svih kombinacija, tipkovnica, animacije < 5 s).

## 2026-12-17 — Revizija, krug 7
- Animacije zubi sada sigurno završe unutar 5 s (prije ~5,5 s s povratkom u položaj): mozaik u zaglavlju 3 skoka, val u plavom luku 3,6 s; niz se ne nastavlja ako se stranica pomakne pa vrati.
- Ostalo (pravni tekstovi, svi citirani članci, poveznice, konfiguracija, kontrast svih kombinacija) bez pogrešaka.

## 2026-12-17 — Revizija, krug 6
- Pristupačnost: animacije više ne traju beskonačno (WCAG 2.2.2) — zubi u zaglavlju i u plavom luku te blagdanska zvijezda pokrenu se jednom (do 5 s), poslije reagiraju samo na prijelaz mišem.
- Inicijal članka za teme Uskrs (zelena), Popust (crvena) i Ljeto (plava) — koraljna je na krem podlozi imala premalen kontrast.
- Prijelaz mišem na „← Sve novosti“ u obojenom zaglavlju i na velikom broju telefona u Kontaktu više ne mijenja boju teksta (kontrast), nego podcrta / obrub.
- Poveznica na karti: naziv za čitače zaslona sadrži vidljivi tekst „Paušek Dental“.
- Dokumentacija: kolačići su ZEK čl. 43. st. 4. (ne čl. 100.); teme nemaju više polje „oznaka“; pločica citata je u boji teme.

## 2026-12-17 — Revizija, krug 5
- **CMS: `.pages.yml` nije bio ispravan YAML** (od 16. 12. u 21:01, polje „Potpis slike“: „Foto: …“ bez navodnika) — popravljeno. Build sada prvo provjerava `.pages.yml` (`scripts/provjeri-pages-yml.mjs`) i staje ako je neispravan.
- Pristupačnost (WCAG AA, kontrast ≥ 4,5 : 1) za boje novosti koje se još ne vide, ali se mogu odabrati: sažetak i datum na koraljnoj i lila podlozi tamniji, na zelenoj puna bijela; kategorija na kartici bez prozirnosti; brojevi zuba u ilustraciji „Ordinacija od 1994.“ svjetliji.
- Upute: jedinstveno pravilo za veličinu fotografija (naslovna slika novosti 2000 px, ostale 1600 px).
- Hrvatski navodnici („…“) u uputama, README-u, CMS-u i komentarima.

## 2026-12-16 — Revizija, krug 4
- Pravna provjera ponovno bez pogrešaka.
- Pristupačnost (WCAG AA): sivi tekst (uloge u timu, potpis slike, opisi) tamniji — kontrast ≥ 4,5 : 1; oznaka „© OpenStreetMap“ bez prozirnosti; okvir fokusa vidljiv i na obojenim podlogama (podnožje, Kontakt, zaglavlja novosti, traka s novošću); vodoravni popis tima na mobitelu dostupan i tipkovnicom.
- Adresa u podacima za tražilice (schema.org) sada se uzima iz Kontakta u CMS-u, kako upute i navode.
- Novost „Trideset i dvije godine…“: hrvatski navodnici („…“).

## 2026-12-16 — Revizija, krug 3 (završni)
- Pravna provjera: svaki navod na obje pravne stranice potvrđen doslovnim citatom iz primarnog izvora — **bez pogrešaka**.
- Pristupačnost (WCAG AA): oznake „E-mail“ i „Adresa“ u mobilnom izborniku dovoljno kontrastne; poveznice u okviru s podacima o ordinaciji podcrtane (ne razlikuju se samo bojom); naziv poveznice adrese u izborniku podudara se s vidljivim tekstom.
- `robots.txt` se gradi kao `sitemap.xml` (ispravne putanje i na probnoj adresi).
- Dokumentacija: README (oznaka „Novo“ i traka na naslovnici, putanja za /admin) i infrastruktura (zaštita od prikaza u tuđem okviru) usklađeni s kodom.

## 2026-12-16 — Revizija, krug 2 (dva nova nezavisna recenzenta, nalazi provjereni u izvorima)
- Pravila privatnosti: rok čuvanja dentalne dokumentacije 10 godina i pravo na uvid (čl. 29. Zakona o dentalnoj medicini); GitHubov rok čuvanja opisan njegovim kriterijima; razdvojeno što je naša pravna osnova (objava stranice) od GitHubovog bilježenja; „drugi izvršitelj obrade“ (pojam iz GDPR-a); osnove za pacijente uključuju i skrb na teret HZZO-a; klik na kartu otvara Google Karte; precizni navodi (čl. 12. st. 6., čl. 17. st. 3. t. (b) i (c), čl. 77.); jezični ispravci.
- Impressum: „ministarstva nadležnog za zdravstvo“ (ordinacija radi od 1994.), jezični ispravci.
- `/admin` također ne šalje adresu stranice (referrer); stranica 404 nema canonical; `sitemap.xml` koristi stvarnu adresu (na probnoj adresi s `/website`); kontrast poveznica u podnožju ≥ 4,5 : 1 (WCAG AA).
- Dokumentacija: tablica činjenica u tehničkoj dokumentaciji dopunjena (GitHub, Fastly, referrer, rokovi, nadzor), otvorene stavke ažurirane, README i infrastruktura usklađeni.

## 2026-12-16 — Revizija, krug 1 (dva nezavisna recenzenta, svi nalazi provjereni u izvorima)
- Pravila privatnosti: GitHub kao voditelj obrade točno prema njegovoj izjavi (GitHub, Inc. ili GitHub B.V.); Fastly s poveznicom na GitHubov popis podizvršitelja; mehanizmi prijenosa točno kako ih GitHub navodi, s izravnim poveznicama na odluke Komisije; karta opisana kao crtež ugrađen u stranicu; osnove za pacijente razdvojene (vlastite usluge / zakonske obveze), primatelji (HZZO i tijela prema propisima); profesionalna tajna i za ostale radnike (čl. 163. ZZZ); ograničenje brisanja medicinske dokumentacije (čl. 17. st. 3.); uvjeti prava na prigovor (čl. 21.), besplatnost „u pravilu“ (čl. 12. st. 5.) i obavijest o produljenju roka s razlozima (čl. 12. st. 3.); jezični ispravci.
- Impressum: upis u Nacionalni registar pružatelja zdravstvene zaštite (čl. 42. ZZZ), profesionalni naziv i država odobrenja, adresa Ministarstva zdravstva, nadzor HZZO-a (čl. 94. ZOZO), jezični ispravci.
- Vanjske stranice više ne dobivaju adresu stranice s koje posjetitelj dolazi (Referrer-Policy `same-origin`).
- Kanonski URL i schema.org `url` na probnoj adresi sada uključuju `/website` (prije su vodili na nepostojeću adresu).
- Upute za uređivanje: jezični ispravci, čl. 34. i 42. Zakona o dentalnoj medicini, verzija 1.1.

## 2026-12-16 — Treća revizija (vlastita + nezavisni recenzent)
- Pravila privatnosti prerađena: GitHub kao samostalni voditelj obrade i CDN Fastly; za prijenos izvan EU-a navedene odluke Komisije (2023/1795 i 2021/914) i gdje su objavljene; za podatke pacijenata dodane osnove iz čl. 6. (b) i (c) uz čl. 9., profesionalna tajna (čl. 27. Zakona o dentalnoj medicini); točni nazivi iz hrvatskog teksta GDPR-a („prije sklapanja ugovora“, „zdravstvene skrbi“, „treće strane“, „pritužba“); odvojene osnove za dogovor termina i ostale upite; Google Ireland Limited i ostale vanjske poveznice; adresa /admin; besplatnost prava i rok „od zaprimanja zahtjeva“; jezični ispravci (npr. „IP-adresa“, „o pojedinostima je najbolje razgovarati“).
- Impressum: pojam iz zakona („davatelj usluga informacijskog društva“), država odobrenja profesionalnog naziva, nadzor HZZO-a nad ugovornim obvezama, ispravljena rečenica o OpenStreetMapu.
- Sigurnost: slike se smiju učitavati samo s iste stranice (CSP), pa obećanje „bez vanjskih poslužitelja“ ne može slučajno postati netočno.
- Upute za uređivanje: slike samo učitavati, pravila Komore za oglašavanje, popusti (uvjeti; ne ispod najniže cijene Komore), pristanak djelatnika.

## 2026-12-16 — Druga, potpuna provjera usklađenosti (primarni izvori)
- **Ispravljeno:** adresa AZOP-a (Ulica Metela Ožegovića 16 — prema službenoj stranici azop.hr; dodan i telefon) i naziv zakona u Impressumu (Zakon o dentalnoj medicini).
- Pravila privatnosti: navedeni točni mehanizmi prijenosa podataka koje GitHub koristi (standardne ugovorne klauzule EK i Okvir za privatnost podataka EU–SAD).
- Impressum dopunjen: rješenje Ministarstva zdravstva (čl. 50. Zakona o zdravstvenoj zaštiti), nadzor (zdravstvena inspekcija Ministarstva zdravstva, stručni nadzor Komore), Zakon o zdravstvenoj zaštiti među pravilima struke, atribucija karte (OpenStreetMap, licenca ODbL).
- Karta: oznaka „© OpenStreetMap“ sada je zasebna poveznica na stranicu s licencom (prije je bila unutar poveznice na Google Karte i skrivena na mobitelu).
- Provjereno i bez potrebe za izmjenom: zakon o pristupačnosti (ne primjenjuje se), kolačići, oglašavanje. Tablica s izvorima u tehničkoj dokumentaciji.

## 2026-12-16 — Karta: XV. gimnazija na stvarnom mjestu
- Ilustracija kalkulatora s natpisom „XV. gimnazija“ na karti stajala je oko 80 m zapadno od škole (na ulici Jordanovac); sada stoji na samoj školi (Jordanovac 8, prema OpenStreetMapu). Pin, natpisi ulica i žirafa su nepromijenjeni.

## 2026-12-16 — Provjera usklađenosti; Impressum
- Pravila privatnosti dopunjena prema čl. 12. i 13. GDPR-a: GitHub ne navodi rok čuvanja zapisa, e-pošta se čuva kod pružatelja usluge e-pošte, davanje podataka nije obveza (ali bez njih nema odgovora), rok odgovora može se produljiti za dva mjeseca, moguća potvrda identiteta.
- Nova stranica **Impressum** (`/impressum/`) s podacima koje traži čl. 6. Zakona o elektroničkoj trgovini (pružatelj, profesionalni naziv, Hrvatska komora dentalne medicine, pravila struke); poveznica u podnožju uz Pravila privatnosti, uređuje se u Pages CMS-u. Broj upisa u registar i (ako postoji) porezni broj dodaje ordinacija.
- Sadržaj stranice provjeren prema Kodeksu dentalne etike i Pravilniku Komore o oglašavanju: bez cijena, jamstava, zahvala i fotografija pacijenata. Detalji u tehničkoj dokumentaciji.

## 2026-12-16 — Pravila privatnosti
- Nova stranica **Pravila privatnosti** (`/privatnost/`), s poveznicom u podnožju svake stranice i u `sitemap.xml`. Sadrži sve što članak 13. GDPR-a traži za ovu stranicu, i ništa što nije provjereno: voditelj obrade (automatski iz Kontakta), da stranica nema kolačića, analitike, praćenja ni obrazaca, da poslužitelj (GitHub Pages) bilježi IP adrese radi sigurnosti, obrada upita telefonom/e-poštom i pravne osnove, napomena o podacima pacijenata, Google Karte samo na klik, prava ispitanika (čl. 15.–21.), rok odgovora, pritužba AZOP-u.
- Tekst se uređuje u Pages CMS-u (izbornik „Pravila privatnosti“), s poljem za datum posljednje izmjene. Upute i tehnička dokumentacija dopunjene (uključujući popis činjenica na kojima tekst počiva).

## 2026-12-16 — Usluge: pojavljivanje vezano uz scroll (bez skripte)
- Na iPhoneu su se blokovi usluga (osim Protetike) pojavljivali naglo: dok stranica nakon zamaha klizi, iOS kasni s javljanjem skripti da je blok ušao na ekran, pa je blok bio proziran i onda iskočio. Sada je pojavljivanje CSS animacija vezana uz položaj scrolla (`animation-timeline: view()`, Safari iOS 26+ i Chrome): blok se pretapa i podiže točno koliko je ušao na ekran, bez čekanja na skriptu. Stariji preglednici koriste dosadašnji način.

## 2026-12-16 — Bez rastavljanja riječi u naslovima
- Naslovi i podnaslovi više ne rastavljaju riječi crticom (npr. „go-dine“): cijela riječ uvijek ide u novi red. Samo riječ koja je sama šira od cijelog reda (npr. dugi link) prelomi se da ne izađe iz okvira. Vrijedi za sve naslove na stranici.

## 2026-12-16 — Usluge: uklonjen pravi uzrok trzaja (Parodontologija, Oralna kirurgija)
- Trzale su točno ta dva bloka jer su se pojavljivali u istom trenutku kad je stranica mijenjala oznaku „izvan ekrana“ (`.van`) na drugom dijelu: traka s novošću izlazila je s vrha dok ulazi Parodontologija, a odjeljak „O ordinaciji“ (osmijeh s 24 zuba) ulazio dok ulazi Oralna kirurgija. Svaka takva promjena tjerala je Safari da preračuna cijeli taj dio usred scrolla. Protetika se pojavljuje kad se ništa od toga ne događa, zato je bila glatka.
- Oznaka `.van` i pravilo koje je pauziralo CSS animacije uklonjeni; vidljivost se prati samo u skripti (bez promjena na stranici), a intervali mozaika i osmijeha i dalje rade samo dok su na ekranu. Osmijeh kreće tek kad je dobrim dijelom vidljiv.

## 2026-12-16 — Glatko pojavljivanje blokova usluga u Safariju
- Blokovi usluga (velike plohe s velikim zubom i ikonama) dobivaju vlastiti sloj već pri učitavanju (`will-change`, `contain:paint`), pa Safari pri pojavljivanju usred scrolla samo pomiče gotovu sliku umjesto da je tada iscrtava. Manji elementi (npr. O ordinaciji) to nisu trebali.

## 2026-12-16 — Vraćena animacija blokova usluga
- Blokovi usluga opet se pri scrollu lagano pojavljuju (pretapanje + mali pomak). Bila je privremeno isključena dok se tražio uzrok trzanja u Safariju (uzrok su bile ugniježđene ikone, riješeno u `src/lib/ikone.js`).

## 2026-12-16 — Novosti: bez „Iz ordinacije“; fotografija na mobilnoj kartici
- Zaglavlje stranice Novosti više nema natpis „Iz ordinacije“.
- Na mobitelu kartica s naslovnom fotografijom prikazuje fotografiju preko cijele širine na vrhu kartice (16 : 9), umjesto male sličice u kutu pored naslova. Fotografija se na prijelaz mišem više ne naginje (ikone i pločice i dalje da).

## 2026-12-16 — Naslovnica preko cijelog ekrana i na iOS-u 26
- `viewport-fit=cover`: na iOS-u 26 Safari zonu ispod plutajuće donje trake nije računao u visinu stranice, pa je ispod naslovnice virila traka s novošću. Sada stranica ide preko cijelog ekrana; vodoravni razmaci poštuju izrez kamere u položenom telefonu (`env(safe-area-inset-*)`), a tekst naslovnice ima donji razmak da ne ostane ispod trake.

## 2026-12-16 — Safari: usluge bez trzaja; animacije vraćene
- Vraćene animacije na mobitelu (lebdenje i poskakivanje zubi, zvjezdica, „osmijeh“) — uklonjene u prethodnom koraku, ali nisu bile uzrok.
- Pravi uzrok trzaja kad blok usluge uđe na ekran u Safariju: ikone su bile `<use>` simbola koji i sam sadrži `<use>` (zub), što Safari sporo iscrtava. Ikone i veliki zubi u uslugama sada se ugrađuju izravno pri izgradnji (`src/lib/ikone.js`); izgled je identičan.

## 2026-12-16 — Bez oznake kategorije na karticama
- Traka na naslovnici i kartice u Novostima više ne prikazuju oznaku („Čestitka“, „Restaurativna stomatologija…“); u tom redu stoji samo datum. Polje **Kategorija** uklonjeno je iz obrasca u CMS-u (stari unosi i dalje rade). Upute i tehnička dokumentacija ažurirane.

## 2026-12-16 — Glatkiji scroll na iPhoneu; naslovnica preko cijelog ekrana u Safariju
- **Naslovnica na mobitelu** sada zauzima cijeli prvi ekran i u Safariju (`100lvh`): u novom iOS-u donja traka pluta preko stranice, pa je prije ispod naslova virila traka s novošću. Zadnji redak teksta ima razmak visine te trake.
- **Uređaji na dodir:** bez beskonačnih animacija (lebdenje i nasumično poskakivanje zubi u mozaiku, zvjezdica, značka); „osmijeh“ sa zubima jednom prođe valom kad dođe na ekran; otkrivanje sekcija je samo kratko pretapanje. Uklonjeni unaprijed pripremljeni slojevi (`will-change`) koji su na iPhoneu trošili memoriju. Safarijeva prozirna traka zamućuje sve ispod sebe u svakom kadru, pa je mirna stranica preduvjet glatkog scrolla. Na računalu (miš) animacije ostaju.

## 2026-12-16 — Safari bez trzanja; kontakt u izborniku; tema Obavijest; robusnost
- **Safari, scroll kod usluga:** pravi uzrok bile su animacije koje su radile i izvan ekrana (mozaik zubi u naslovu, „osmijeh“ sa zubima koji je titrao svakih 0,22 s, zvjezdica u traci). Sada stoje čim nisu vidljive, a blokovi usluga se više ne animiraju pri ulasku.
- **Boje nakon objave:** `style.css` i `site.js` dobivaju oznaku verzije, pa preglednik nakon izmjene uvijek učita novu datoteku. Prije se mogao dobiti novi HTML sa starim CSS-om (zato se Božić na trenutak prikazao žuto umjesto crveno).
- **Mobilni izbornik:** e-mail i adresa više nisu goli tekst nego pločice s obojenom ikonom (omotnica, oznaka lokacije), oznakom i podatkom; adresa otvara upute u Google Kartama.
- **Nova tema Obavijest** (radno vrijeme, zatvoreno): mint, pločice sat, kalendar, znak informacije i kutnjak s kvačicom.
- **Robusnost novosti:** prazna ili nepoznata polja iz CMS-a više ne mogu srušiti izgradnju; duge riječi u naslovima se rastavljaju; kartice u dva stupca imaju naslov ispod sličice punom širinom (prije se tekst stiskao u uski stupac).
- Upute (HTML + PDF) i tehnička dokumentacija ažurirane.

## 2026-12-16 — Teme i boje novosti; glatki scroll na Safariju; slika odmah
- **Teme (predlošci) novosti u CMS-u:** uz standardnu sada Božić i Nova godina, Uskrs, Popust / akcija i Ljeto / godišnji odmor. Svaka ima svoju boju podloge, boju inicijala i navodnika te četiri pločice u stilu mozaika zubi (Uskrs: pisanica, kutnjak-zeko, tulipan, pile; Popust: posto, etiketa, blistavi kutnjak, značka; Ljeto: sunce, valovi, suncobran, sladoled).
- **Novo polje Boja:** automatska (prema temi) ili žuta, koraljna, mint, ružičasta, lila, plava, crvena, zelena, tamnoplava; vrijedi za zaglavlje objave, karticu u Novostima i traku na naslovnici. Na tamnim bojama tekst je bijeli.
- Kod se sveo na jedno mjesto: `src/lib/teme.js` (umjesto `blagdani.js`) i `TemaPlocice.astro` (umjesto `BlagdanskePlocice.astro`).
- **Safari, scroll:** uklonjen zamućeni (blur) prozirni izbornik koji je Safari preračunavao pri svakom pomaku; blokovi usluga se sada samo glatko pretope (bez pomaka), a ostale sekcije imaju manji pomak i unaprijed pripremljen sloj. Klasa izbornika pri scrollu mijenja se samo kad se stanje stvarno promijeni.
- **Slika u objavi:** naslovna slika učitava se odmah s prioritetom (`preload` + `fetchpriority=high`), pa se pojavljuje zajedno sa stranicom umjesto naknadno.
- Novosti: kartice se više ne mogu proširiti izvan okvira (dugi naslovi u dva stupca); na mobitelu pločice teme stoje u retku iznad naslova, a sličica u kutu više ne prekriva naslov.
- Upute za uređivanje (HTML + PDF) i tehnička dokumentacija ažurirane.

## 2026-12-16 — Naslovna slika članka kao u novinama
- Naslovna slika novosti sada je „lead“ fotografija po uzoru na velike novine i magazine: šira od stupca teksta, u omjeru 16 : 9, donjim dijelom ulazi u obojeno zaglavlje; na mobitelu ide od ruba do ruba (3 : 2).
- Novo polje u CMS-u **Potpis slike** (`coverPotpis`): sitni potpis ispod slike (npr. „Foto: Ingmar / Unsplash“). Upute i tehnička dokumentacija ažurirane.

## 2026-12-16 — Odziv na klik i dodir (logo, izbornik)
- Uklonjen sivi/plavi „bljesak“ preglednika pri dodiru na mobitelu. Umjesto njega: logo se pri kliku/dodiru lagano smanji i nagne, a naziv zaplavi; gumb izbornika na dodir dobije okruglu svijetlu podlogu i lagano se „utisne“. Mišem: logo se nagne na prijelaz. Okvir fokusa ostaje samo za tipkovnicu (pristupačnost).

## 2026-12-16 — Blagdanske boje; dorađena čestitka; upute
- Tema „blagdani“ sada je u božićnim bojama: crvena podloga s bijelim tekstom (traka na naslovnici, kartica u Novostima, zaglavlje članka), pločice u crvenoj, zelenoj, bijeloj, boji medenjaka i zlatnoj; u članku crveni inicijal i zelena pločica navodnika. Boje su CSS varijable `--b-*` u `public/style.css`.
- Čestitka: jezično dotjerane dvije rečenice („…šalama koje i nama i vama olakšaju posjet“, „jednu malu, stručnu molbu“).
- Naslovnica: „Povjerenje građeno tri desetljeća“ (broj riječima).
- Upute za uređivanje: opis boja teme „blagdani“, gdje se prikazuje kategorija, napomena da traka za blagdane zadržava pločice i savjet za istaknuti citat (`>` na početku retka). PDF-ovi ponovno generirani.

## 2026-12-16 — Novi izgled citata; veći inicijal
- Citat u članku: žuta pločica koja izlazi iz stupca teksta, krupan Playfair, a u kutu plava kvadratna pločica s navodnikom (u jeziku mozaika zubi).
- Inicijal prvog odlomka preko 4 retka (kratak prvi odlomak: 2 retka, da ne gura sljedeći odlomak).

## 2026-12-16 — Članak: vraćen prethodni izgled uz ispravke; fotografija u čestitci
- Centrirani „dugo čitanje“ izgled vraćen na prethodni (obojeno zaglavlje, tekst kao u tjedniku), uz ispravke: maknuta rubrika „Čestitka“ iznad naslova; blagdanske pločice desno okomito centrirane i izvan stupca teksta (na manjim ekranima red od četiri pločice uz „← Sve novosti“); veći razmak između inicijala i teksta.
- Čestitka dobila naslovnu fotografiju (božićno drvce, Unsplash, besplatna licenca) u `public/images/novosti/bozicno-drvce.jpg`; navodnici u tekstu “…”.
- Traka najnovije novosti na naslovnici: maknut tekst „Pročitajte čestitku →“; cijela traka je poveznica (na prijelaz mišem naslov se podcrta).

## 2026-12-16 — Članak kao premium novinski tekst („dugo čitanje“)
- Zaglavlje članka više nije obojeni blok s tekstom uz rub: sve je centrirano na krem podlozi — amblem (blagdanske pločice / ikona usluge), rubrika, velik naslov, kurzivni uvod, potpis između linija („Ordinacija Paušek Dental · 16. prosinca 2026. · 1 min čitanja“).
- Tekst u užem stupcu, veći i prozračniji; **inicijal preko 4 retka** i prvi redak verzalom; citat velik i centriran s koraljnim navodnikom; „---“ u tekstu postaje ukrasni razdjelnik u bojama logotipa.

## 2026-12-16 — Novosti kao članak iz časopisa; blagdanske pločice umjesto pahulja
- **Izgled objavljene novosti** po uzoru na tipografiju tjednika The Economist (njihovi fontovi nisu slobodni pa je uzet najbliži slobodni): tekst u fontu **Source Serif 4** (SIL OFL, lokalno, s hrvatskim znakovima), naslov ostaje Playfair. Rubrika (kategorija), velik naslov, sažetak kao kurzivni podnaslov, datum riječima („16. prosinca 2026.“), **veliko početno slovo** (inicijal), istaknuti citat, uredni podnaslovi, popisi, slike s potpisom i kvadratić na kraju teksta. Isti serif i u sažecima na karticama i u traci.
- **Blagdanski izgled preuređen** (stari tamnoplavi gradijent s pahuljama izbačen): sada koraljna podloga i četiri pločice u istom stilu kao zubi u zaglavlju naslovnice — jelka, kutnjak s Djedovom kapom, poklon i zvijezda. Vrijedi za traku na naslovnici (na računalu tekst + pločice 2×2, na mobitelu pločice u redu iznad teksta), karticu u Novostima i zaglavlje članka.
- Čestitka: hrvatski zatvarajući navodnici („…”).

## 2026-12-16 — Nova čestitka; žirafa u parku na mobilnoj karti
- Karta na mobitelu: maknut natpis „ZOO →“, žirafa premještena gore u zeleni dio parka Maksimir (malo manja, da cijela stane).
- Blagdanska čestitka prepisana toplije i osobnije: „Trideset i dvije godine vaših osmijeha“ (zahvala, blagdanske želje, savjet o četkici nakon kolača, potpis cijelog tima).
- Provjera bilješki sa sastanka: sve stavke provedene.

## 2026-12-16 — Zadane postavke, bez ponavljanja, kontakt s dvotočkom
- Uključeno po zadanom: traka s najnovijom novošću ispod naslova i obojeni okviri za tim (s inicijalima dok nema fotografije); u CMS-u oba prekidača imaju zadanu vrijednost „uključeno“.
- Provjera ponavljanja teksta: rečenica „Ordinacija dentalne medicine Đurđica Paušek, dr. med. dent., uspješno posluje od 1994. godine.“ bila je i u podnaslovu i u O ordinaciji — iz O ordinaciji maknuta (ostaje u podnaslovu).
- Kontakt: „Adresa:“ i „E-mail:“ s dvotočkom.
- Karta na mobitelu: maknut natpis „© OpenStreetMap“ (na računalu ostaje).

## 2026-12-16 — Novi logo; najnovija novost ispod naslova; blagdanska čestitka; karta na mobitelu
- **Novi logo „Kruna i korijen“**: kruna cobalt (na tamnom krem), korijeni coral i žuti — umjesto crnog zuba. U zaglavlju, footeru i uputama (HTML + PDF). Dodani favicon (SVG + ICO), ikona za iPhone/Android, `site.webmanifest`, slika za dijeljenje na društvenim mrežama (`og-image.png`, 1200×630) te logo i slika u schema.org podacima.
- **Najnovija novost odmah ispod naslova naslovnice**: plava traka s medaljonom, naslovom, sažetkom i strelicom. U CMS-u: Naslovnica → „Prikaži najnoviju novost ispod naslova“ (uključeno).
- **Tema novosti „blagdani“** (CMS polje „Tema“): tamnoplava podloga s blagdanskim uzorkom — pahulje složene od sjekutića, zvjezdice i kuglice-kutnjaci (lagano se vrte, trepere i njišu; bez animacije ako je korisnik to isključio). Vrijedi za traku na naslovnici, karticu u Novostima i zaglavlje članka.
- **Nova novost: blagdanska čestitka** „Mirne i vesele blagdane“ (16. 12. 2026.).
- **Tim — prekidač u CMS-u** „Obojeni okviri i bez fotografije“: uključen = svaki član ima obojeni okvir (bez fotografije s inicijalima); isključen (zadano) = okvir se pojavi tek s fotografijom.
- Novosti: naslovna slika (`Slika`) prikazuje se i umjesto ikone na kartici i u traci; slike u tekstu kao i dosad.
- **Karta**: MIOC je sada kalkulator s π i natpis „XV. gimnazija“ (umjesto ploče); na mobitelu se vide obje ilustracije (dodana žirafa s natpisom „ZOO →“ unutar vidljivog dijela); na mobitelu maknut gumb „Upute do ordinacije“ (cijela karta i dalje vodi na upute).
- Upute za uređivanje (HTML + PDF) i tehnička dokumentacija dopunjene.

## 2026-12-16 — Nova karta; tekst Tima; usluge kompaktnije
- **Nova karta** okolice (odzumirano, ≈ 2,4 km): prirodni natpisi uz ceste (Petrova ulica, Jordanovac, Bukovačka cesta, Klovićeva, Maksimirska cesta), Božidarevićeva istaknuta, Park Maksimir s jezerima. Ilustracije: žirafa u Maksimiru (zoološki vrt) i ploča s π / ∫ / x² uz MIOC (XV. gimnazija). Generira se skriptom `scripts/karta/generiraj.py` (upute u `scripts/karta/README.md`). Na mobitelu je natpis ordinacije iznad pina.
- Tim — uvodni tekst: „Svakom pacijentu pristupamo individualno, uvažavajući njegove potrebe, želje i osobnosti.“
- Usluge: blokovi niži (sada po dvije stavke), manje praznog prostora.

## 2026-12-16 — Točan naziv ordinacije; O ordinaciji bez okvira HZZO; tim bez praznih okvira (sa sastanka)
- Naziv provjeren (stara stranica, registri): riječ je o **ordinaciji**, ne poliklinici. Svugdje ujednačeno: **„Ordinacija dentalne medicine Đurđica Paušek, dr. med. dent.“** (podnaslov naslovnice, footer, O ordinaciji, opisi za Google, schema).
- O ordinaciji: maknuti okviri „Pokriva HZZO“ i „Vanstandardne usluge“; umjesto njih odlomak „Pružamo širok spektar privatnih dentalnih usluga… prema važećem cjeniku ordinacije.“, a „Zahvaljujemo vam na dugogodišnjem povjerenju.“ je na kraju. Polja okvira maknuta iz CMS-a.
- Tim: dok član nema fotografiju, nema ni obojenog okvira — samo ime, titula i uloga (na mobitelu kao uredan popis). Okvir se pojavi čim se doda fotografija. Upute (HTML + PDF) usklađene.

## 2026-12-16 — Tim: novi sastav, ime ispred titule (sa sastanka)
- Tim sada: **Đurđica Paušek, dr. med. dent.**; **Marija Đurić, dr. med. dent.** (ranije Topić); **Ivona Barišić, dr. med. dent.** (nova); **Ines Ćibarić**, dentalna asistentica; **Jakica Lozančić**, dentalna asistentica. Daria Havoić Korpar maknuta (više ne radi u ordinaciji).
- Prvo ime i prezime, pa titula: u CMS-u se upisuje „Ime Prezime, titula“; na stranici je titula manjim slovima ispod imena.
- Raspored: na širokom ekranu 5 u redu, na srednjem 3 + 2, na mobitelu vodoravno listanje; dodane boje za 4. i 5. člana. Upute (HTML + PDF) dopunjene.

## 2026-12-16 — Usluge preuređene (sa sastanka)
- Restaurativna stomatologija i endodoncija: maknuto „Ispuni u sklopu HZZO-a“.
- Parodontologija: „Skidanje…“ → „Uklanjanje mekih i tvrdih naslaga“; maknuto „Poliranje zuba“.
- Protetika: „Krunice i mostovi (metal-keramika, puna keramika, cirkon-keramika) te krunice na implantatima“; proteze i materijali spojeni u „Djelomične i totalne proteze (akrilat, wironit, bezmetalna thermopress)“.
- Oralna kirurgija: „Dentalne ekstrakcije i manji kirurški zahvati“ i „Konzultacije o implantološkoj terapiji“ (umjesto ekstrakcija/šivanja/konzultacija za implantate).

## 2026-12-16 — Naslovnica bez trake novosti; Usluge bez uvoda o HZZO-u (sa sastanka)
- Maknuta tamna traka „Novost u ordinaciji“ s naslovnice (novosti su i dalje na stranici Novosti).
- Usluge: maknuta rečenica „Dio usluga pokriva HZZO. Vanstandardne usluge naplaćuju se po posebnom cjeniku…“ (polje Uvodni tekst u CMS-u sada je opcionalno i prazno).
- CMS: kvačica kod novosti preimenovana iz „Istakni na naslovnici“ u **Oznaka „Novo“** (to je sad jedino što radi). Upute (HTML + PDF) i tehnička dokumentacija usklađene.

## 2026-12-16 — Novi podnaslov; zubi bez brojeva (sa sastanka)
- Podnaslov naslovnice: **„Povjerenje građeno 3 desetljeća. Ordinacija dentalne medicine dr. Đurđica Paušek uspješno posluje od 1994. godine.“** (polje Podnaslov u CMS-u). „dr.“ se ne odvaja od imena na kraju retka.
- Mozaik zubi u zaglavlju: maknuti brojevi zuba (11, 13, 14…) s pločica.

## 2026-12-16 — Novi naslov naslovnice (sa sastanka)
- Naslov naslovnice: „Ordinacija dentalne medicine“ → **„Dentalna skrb kojoj se vraćate“** (polje Naslov u CMS-u, `src/data/naslovnica.json`). Naslov kartice preglednika i opis za Google ostaju „Ordinacija dentalne medicine, Zagreb“ (pretraživanje).

## 2026-12-15 — Novosti na desktopu
- Kartica novosti: sažetak i naslov više nisu stisnuti u uski stupac (razmak za ikonu sada je na kartici, ne na tekstu) — naslov u jednom retku, sažetak normalne širine.
- Kratka stranica na visokom ekranu: višak visine ide u popis novosti, a ne kao krem praznina između narančaste trake i footera.

## 2026-12-15 — Footer kao zasebna komponenta
- Footer izdvojen u `src/components/Footer.astro` (uključuje ga `Base.astro`) — jedan izvor za sve stranice; provjereno da je identičan na naslovnoj, Novostima, članku i 404.

## 2026-12-15 — Mobilni izbornik bez „štucanja“
- Klik na „Novosti“ (ili drugu stranicu) u mobilnom izborniku više ne zatvara izbornik prije prelaska — prije se na trenutak vidjela naslovna. Izbornik se zatvara samo za skokove unutar iste stranice (Usluge, Tim…), a i pri povratku tipkom Natrag.

## 2026-12-15 — Tamno ispod footera (Safari), atribucija karte na karti
- Područje ispod footera u Safariju (iOS 26 ga boji prema boji pozadine stranice) sada je tamno kao footer: pozadinska boja `body` je tamna, a krem se crta kao slika preko svega osim dna.
- „Karta © OpenStreetMap suradnici“ maknuto iz footera; mala oznaka „© OpenStreetMap“ sada je u kutu same karte (licenca OSM podataka traži atribuciju uz kartu).

## 2026-12-15 — Mobilna naslovna bez strelice; „Novo“ maknut s usluge
- Naslovna na mobitelu: maknuta traka „Usluge ↓“. Mozaik sada ima svih 12 pločica (3 reda, s „Od 1994.“) i raste da s naslovom ispuni cijeli prvi ekran; zubi lagano lebde, a „poskakuju“ češće.
- Usluge: maknuta oznaka „Novo“ sa „Ručna i strojna endodoncija“ (u CMS-u je kvačica „Novo“ i dalje dostupna).

## 2026-12-15 — Mobilna naslovna, novi footer, redizajn Novosti
- **Naslovna na mobitelu** sada ispunjava točno prvi ekran (Safari i Chrome, `100svh`): mozaik zuba + naslov + podnaslov, a na dnu traka „Usluge ↓“. Sekcija Usluge se više ne vidi dok se ne scrolla. „HZZO-a“ se više ne lomi na crtici.
- **Footer** preuređen: logo i puni naziv ordinacije, stupci Adresa i Kontakt (klikabilni telefon i e-mail), donja linija s © i atribucijom karte. Prostor ispod footera (iOS „bounce“) sada je iste tamne boje, ne svijetle.
- **Novosti** redizajnirane u stilu ostatka stranice: plavo zaglavlje s pločicama zuba, novosti kao obojeni blokovi (kao Usluge), koraljna traka „Imate pitanje?“ s telefonom. Članak: žuto zaglavlje s ikonom, čitljiviji tekst.

## 2026-12-15 — Organizacija: 2FA i prava članova
- Organizacija `pausek-dental`: obavezna dvostruka provjera (2FA) — bez „Only allow secure methods“ (Drago ima SMS kao rezervu); članovi više ne mogu brisati/prenositi repozitorije ni mijenjati vidljivost. Postavljeno kroz GitHub sučelje, provjereno API-jem; oba člana ostala.

## 2026-12-15 — Prva izmjena kroz Pages CMS; upute
- Podnaslov naslovnice promijenjen **kroz Pages CMS** (commit `8a4ed3e`, „via Pages CMS“): „…Ordinacija posluje od 1994. Ugovorna ordinacija HZZO-a.“ — prva potvrda da spremanje iz CMS-a radi i objavljuje se.
- Provjereno u CMS-u: nova novost počinje bez datuma; postojeća „Strojna endodoncija“ otvara se s praznim datumom.
- `upute/slike/nova-novost.jpg` ponovno snimljena (datum opcionalan), `upute-za-uredjivanje.pdf` obnovljen.

## 2026-12-15 — Ispravci sadržaja prema staroj stranici
- Opis stranice za tražilice: „Ugovorna ordinacija HZZO-a od 1994.“ → „Ordinacija posluje od 1994. Ugovorna ordinacija HZZO-a.“ (stara stranica: posluje od 1994.; ugovor s HZZO-om bez godine). Podnaslov naslovnice mijenja se kroz CMS.
- Usluge: „Konzultacije za implantate i implanto-protetika u dogovoru s vanjskim suradnicima“ (kako piše na staroj stranici).
- Novosti: datum opet opcionalan (CMS `default: ""` — nove i postojeće novosti ne dobivaju sam od sebe današnji datum); „Strojna endodoncija“ bez datuma, kao na staroj stranici. Upute za urednike usklađene.

## 2026-12-15 — Hardening: usklađivanje s AUDIO/Rotary stanjem nakon 8.12.
- GitHub (API): okruženje `github-pages` — administratori više ne mogu zaobići pravilo grane; grane spojenih PR-ova brišu se same; organizacija — novi repozitoriji automatski dobivaju Dependabot, graf ovisnosti i secret scanning s blokadom.
- Sken: povijest gita, datoteke u repou, izgradnja, živa stranica (izvorne datoteke 404), slike (bez EXIF/GPS) — čisto.
- Probno vraćanje: svježi klon + izgradnja = 22/22 datoteke istovjetne živoj stranici.
- Nadzor: zakazana pokretanja `monitor.yml` rade (24).
- Nalazi zapisani u `upute/tehnicka-dokumentacija.md` (odj. 2 i 10): stara WordPress stranica na istom poslužitelju kao pošta (otkriva korisničko ime administratora); `mail` je CNAME na apex (bitno za prelazak domene); DMARC `p=none`.
- Dokumentacija ažurirana (tehnička dok., HANDOVER, pregled sustava + PDF).

## 2026-12-15 — Ažuriranje ovisnosti
- Dependabot PR #1 spojen: `astro` 7.5.0, `@astrojs/markdoc` 2.1.7. Lokalno provjereno: izgradnja prolazi, izlaz istovjetan prethodnom.
- `overrides` u `package.json`: `css-what` ^8.1.0 — zatvara 5 umjerenih ranjivosti (GHSA-4x64-245j-54h4, GHSA-2xp8-p559-r942, GHSA-9j36-46c5-8qff) u lancu astro → svgo → css-select → css-what. Ranjivost je samo u alatu za izgradnju, ne u objavljenoj stranici. `npm audit`: 0. Izlaz izgradnje istovjetan. Kad Astro/svgo sami pređu na css-what 8.1+, override se može maknuti.

## 2026-12-04 — Novi hover u navigaciji: marker
- Umjesto zuba iznad linka: žuta traka (butter) se iza donjeg dijela riječi povuče slijeva nadesno, kao marker. Trenutna stranica ima stalnu traku u metvica-zelenoj (mint). Isto i pri fokusu tipkovnicom.

## 2026-12-04 — Smireniji hover u navigaciji
- Zub iznad linka manji (11 px umjesto 18 px), samo se lagano pojavi; bez odskoka i klimanja.

## 2026-12-04 — Dokumentacija i postavke repozitorija (prema AUDIO/Rotary standardu)
- `upute/`: `upute-za-uredjivanje` (HTML + PDF, sa snimkama zaslona CMS-a), `infrastruktura` (HTML + PDF), `tehnicka-dokumentacija.md`, `README.md`; `scripts/upute-pdf.bat` obnavlja PDF-ove.
- `HANDOVER.md`: vlasništvo, dijelovi sustava, održavanje, vraćanje, incidenti, predaja.
- GitHub (API): zaštita grane `main` (bez brisanja i prepisivanja, vrijedi i za administratore), secret scanning + blokada pri pushu, Dependabot upozorenja i sigurnosna ažuriranja, privatno prijavljivanje ranjivosti, Actions samo odobrene akcije vezane na SHA, zadana prava workflowa `read`, isključeni Issues/Projects/Wiki, članovima organizacije zabranjeno stvaranje repozitorija.
- Ručno ostaje (API ne prima): organizacija → „Require 2FA“, zabrana brisanja repozitorija i promjene vidljivosti za članove.

## 2026-12-04 — Hardening i CMS (prema AUDIO/Rotary standardu)
- CMS: stavke popisa (kategorije, usluge, tim, radno vrijeme) prikazuju pravi naziv umjesto „Item #1“ i otvaraju se sklopljene.
- CMS + shema: datum novosti obavezan (kao AUDIO); postojećoj novosti upisan 2026-12-04 (stara stranica datum nema).
- Sigurnost: CSP preko `<meta>` (bez inline skripti; podaci se ne šalju nikamo), referrer politika, zaštita od prikaza u tuđem okviru (`public/frame-guard.js`).
- `public/.well-known/security.txt`, `public/_headers` (zaglavlja za budući Cloudflare Pages), `.github/dependabot.yml` (tjedno npm + Actions).
- `.github/workflows/monitor.yml`: nadzor naslovnice, podstranica i certifikata nakon svake objave i po rasporedu; adresa iz varijable `MONITOR_URL`.
- `npm audit`: 0 ranjivosti.

## 2026-12-04 — Repo prebačen u organizaciju pausek-dental
- `roko222211/pausek-dental` → `pausek-dental/website` (stara adresa preusmjerava).
- Staging: https://pausek-dental.github.io/website/ (`PAGES_BASE_PATH=website`, `PAGES_SITE_URL=https://pausek-dental.github.io`).
- `/admin` vodi na Pages CMS za `pausek-dental/website`.

## 2026-12-04 — Radno vrijeme s oznakom „h“
- Uz sate radnog vremena dodano „h“ (npr. 13:00 – 20:30 h).

## 2026-12-04 — Uklonjena donja traka na mobitelu
- Maknuta fiksna traka „Nazovite / E-mail“ na dnu ekrana na mobitelu (telefon ostaje u zaglavlju izbornika, naslovnici i kontaktu).

## 2026-12-04 — Popravak: footer uvijek na dnu
- Na kratkim stranicama (npr. pojedinačna novost) footer se dizao i ispod njega ostajao prazan prostor; sada je stranica najmanje visine ekrana.

## 2026-12-04 — Popravak: donja traka skrivena dok je izbornik otvoren
- Gumb „Nazovite“ pojavljivao se dvaput (u izborniku i u donjoj traci) kad je mobilni izbornik otvoren.

## 2026-12-04 — Prva verzija (Astro + Pages CMS)
- Dizajn „Živo“ (odobren u showcaseu, dizajn 6) prenesen u Astro: krem podloga, kobalt/koralj/maslac/menta, Playfair Display + Schibsted Grotesk, motiv zubi (mozaik s FDI oznakama, zubni status, ikona za svaku uslugu).
- Stranice: naslovnica (usluge, istaknuta novost, tim, o ordinaciji, karta, kontakt), Novosti (popis + pojedinačna novost), 404, `/admin`, `sitemap.xml`, `robots.txt`.
- Vlastita karta okolice (SVG iz OpenStreetMap podataka), bez ugrađenih vanjskih karata i kolačića.
- CMS (`.pages.yml`): novosti, naslovnica, usluge (s ikonama i oznakom „Novo“), tim (s fotografijama), o ordinaciji, kontakt i radno vrijeme.
- Mobilno: izbornik preko cijelog ekrana, donja traka za poziv, vodoravni karusel tima.
- Sadržaj preuzet sa sadašnje stranice; ništa nije izmišljeno. Datum novosti o strojnoj endodonciji nije poznat pa nije unesen.
- **Otvoreno:** fotografije tima, točan položaj kućnog broja 7 na karti, pravila privatnosti, domena/hosting.
