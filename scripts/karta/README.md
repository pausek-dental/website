# Karta (src/components/karta.svg)

Karta na naslovnici je **vlastiti SVG** generiran iz OpenStreetMap podataka (bez vanjskih servisa u pregledniku, bez kolačića).
Podaci © OpenStreetMap suradnici (ODbL) — atribucija „© OpenStreetMap" je u kutu karte.

## Regeneriranje

```bash
python scripts/karta/generiraj.py
```

Skripta čita `scripts/karta/osm.json` (nije u gitu, ~8 MB) i piše `src/components/karta.svg`.
U skripti se podešava: središte (`LAT0`, `LON0` = Božidarevićeva 7), širina prikaza (`MPU`, ≈ 2,4 km), popis natpisa ulica (`LABELS`), ilustracije (žirafa u Maksimiru, MIOC).
MIOC (kalkulator s π) stoji na težištu školskog zemljišta iz OSM-a (way 352996710 „XV. gimnazija Zagreb", Jordanovac 8; zato u upitu ispod mora ostati red s `amenity=school`); ako ga nema u podacima, koristi se rezervna točka 45.81952, 16.00715.
Nogometaš (silueta u udarcu) stoji na glavnom terenu Stadiona Maksimir (težište OSM way 29574648, `leisure=pitch`, `sport=soccer`, `access=private`, `surface=grass`; rezervna točka 45.8188, 16.0179). Samo na računalu: na mobitelu je stadion izvan vidljivog pojasa, pa nogometaša tamo nema (odluka 22. 12. 2026.). Obris siluete iscrtan je iz CC0 slike „PNG Soccer player silhouette, clipart“ s rawpixel.com (pronađeno preko Openversea; izvorni URL je u komentaru uz `NOGOMETAS_D` u `generiraj.py`): prag tamnih piksela, popunjene bijele linije detalja, praćenje ruba, zaglađivanje i zrcaljenje prema istoku. Loptu crta skripta.
Stil (boje cesta, parkova, natpisa) je u `public/style.css` pod „karta".

## Preuzimanje podataka (ako osm.json ne postoji ili ga treba osvježiti)

Overpass upit (npr. na https://maps.mail.ru/osm/tools/overpass/api/interpreter ili https://overpass-api.de/api/interpreter), rezultat spremiti kao `scripts/karta/osm.json`:

```
[out:json][timeout:120];
(
  way["highway"](45.808,15.980,45.833,16.045);
  way["leisure"~"park|garden|pitch|playground"](45.808,15.980,45.833,16.045);
  relation["leisure"="park"](45.808,15.980,45.833,16.045);
  way["landuse"~"grass|forest|meadow|cemetery|residential|recreation_ground"](45.808,15.980,45.833,16.045);
  relation["landuse"="forest"](45.808,15.980,45.833,16.045);
  relation(1147778);  /* Park šuma Maksimir */
  way["natural"~"water|wood|scrub"](45.808,15.980,45.833,16.045);
  relation["natural"~"water|wood"](45.808,15.980,45.833,16.045);
  way["waterway"](45.808,15.980,45.833,16.045);
  nwr["tourism"="zoo"](45.808,15.980,45.833,16.045);
  nwr["amenity"="school"]["name"~"XV"](45.808,15.980,45.833,16.045);
);
out body; >; out skel qt;
```
