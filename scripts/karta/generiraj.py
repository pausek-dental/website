# -*- coding: utf-8 -*-
"""
Generira src/components/karta.svg iz OpenStreetMap podataka (scripts/karta/osm.json).

Podaci: © OpenStreetMap suradnici (ODbL) — atribucija je u kutu karte na stranici.
Preuzimanje podataka (Overpass), ako treba osvježiti osm.json — vidi README.md u ovoj mapi.

Pokretanje:  python scripts/karta/generiraj.py
"""
import json, math, os, re

ROOT = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(ROOT, 'osm.json')
OUT = os.path.join(ROOT, '..', '..', 'src', 'components', 'karta.svg')

W, H = 1400, 620
LAT0, LON0 = 45.82053, 16.00879          # Božidarevićeva ul. 7 = središte karte (pin)
MPU = 2400 / W                            # metara po jedinici (širina karte ≈ 2,4 km)
KX = 111320 * math.cos(math.radians(LAT0)) / MPU
KY = 110574 / MPU

def P(lat, lon):
    return (W / 2 + (lon - LON0) * KX, H / 2 - (lat - LAT0) * KY)

d = json.load(open(SRC, encoding='utf-8'))
nodes, ways, rels = {}, {}, []
for e in d['elements']:
    if e['type'] == 'node':
        nodes[e['id']] = (e['lat'], e['lon'])
    elif e['type'] == 'way':
        ways[e['id']] = e
    elif e['type'] == 'relation':
        rels.append(e)

def way_pts(w):
    return [P(*nodes[n]) for n in w.get('nodes', []) if n in nodes]

def simplify(pts, tol=0.6):
    if len(pts) < 3: return pts
    (x1, y1), (x2, y2) = pts[0], pts[-1]
    dx, dy = x2 - x1, y2 - y1
    L = math.hypot(dx, dy) or 1e-9
    i, dm = 0, -1
    for k in range(1, len(pts) - 1):
        x, y = pts[k]
        dd = abs(dy * x - dx * y + x2 * y1 - y2 * x1) / L
        if dd > dm: i, dm = k, dd
    if dm <= tol: return [pts[0], pts[-1]]
    return simplify(pts[:i + 1], tol)[:-1] + simplify(pts[i:], tol)

def clip_runs(pts, m=40):
    """Linije: zadrži samo dijelove unutar karte (+ rub), s jednom točkom izvan radi kontinuiteta."""
    inside = [(-m <= x <= W + m and -m <= y <= H + m) for x, y in pts]
    runs, cur = [], []
    for i, p in enumerate(pts):
        near = inside[i] or (i > 0 and inside[i - 1]) or (i + 1 < len(pts) and inside[i + 1])
        if near: cur.append(p)
        elif cur:
            runs.append(cur); cur = []
    if cur: runs.append(cur)
    return [r for r in runs if len(r) > 1]

def fmt(pts, close=False):
    if len(pts) > 4 and pts[0] == pts[-1]:      # zatvoreni prsten: pojednostavi dvije polovice
        h = len(pts) // 2
        pts = simplify(pts[:h + 1])[:-1] + simplify(pts[h:])
    else:
        pts = simplify(pts)
    s = 'M' + 'L'.join(f'{x:.0f} {y:.0f}' for x, y in pts)
    return s + ('Z' if close else '')

def visible(pts, m=60):
    return any(-m <= x <= W + m and -m <= y <= H + m for x, y in pts)

# ---------- površine ----------
def rings_from_relation(r):
    """Spoji vanjske članove multipoligona u zatvorene prstenove."""
    segs = [list(ways[m['ref']]['nodes']) for m in r.get('members', [])
            if m['type'] == 'way' and m.get('role', 'outer') in ('outer', '') and m['ref'] in ways]
    rings = []
    while segs:
        cur = segs.pop(0)
        changed = True
        while cur[0] != cur[-1] and changed:
            changed = False
            for i, s in enumerate(segs):
                if s[0] == cur[-1]: cur += s[1:]
                elif s[-1] == cur[-1]: cur += s[::-1][1:]
                elif s[-1] == cur[0]: cur = s[:-1] + cur
                elif s[0] == cur[0]: cur = s[::-1][:-1] + cur
                else: continue
                segs.pop(i); changed = True; break
        rings.append([P(*nodes[n]) for n in cur if n in nodes])
    return rings

areas = {'park': [], 'water': [], 'pitch': [], 'resi': []}
def area_kind(t):
    if t.get('natural') == 'water' or t.get('water'): return 'water'
    if t.get('leisure') in ('pitch', 'playground'): return 'pitch'
    if t.get('leisure') in ('park', 'garden') or t.get('landuse') in ('grass', 'forest', 'meadow', 'recreation_ground', 'cemetery') \
       or t.get('natural') in ('wood', 'scrub') or t.get('tourism') == 'zoo':
        return 'park'
    if t.get('landuse') == 'residential': return 'resi'
    return None

for w in ways.values():
    t = w.get('tags', {})
    k = area_kind(t)
    if not k or 'highway' in t: continue
    pts = way_pts(w)
    if len(pts) > 2 and w['nodes'][0] == w['nodes'][-1] and visible(pts):
        areas[k].append(fmt(pts, True))
for r in rels:
    k = area_kind(r.get('tags', {}))
    if not k: continue
    for ring in rings_from_relation(r):
        if len(ring) > 2 and visible(ring):
            areas[k].append(fmt(ring, True))

# ---------- ceste ----------
CLS = {
    'trunk': 'maj', 'primary': 'maj', 'secondary': 'maj', 'trunk_link': 'maj', 'primary_link': 'maj', 'secondary_link': 'maj',
    'tertiary': 'ter', 'tertiary_link': 'ter',
    'residential': 'res', 'unclassified': 'res', 'living_street': 'res', 'pedestrian': 'res',
    'service': 'svc',
    'footway': 'path', 'path': 'path', 'cycleway': 'path', 'steps': 'path', 'track': 'path', 'bridleway': 'path',
}
roads = {k: [] for k in ('maj', 'ter', 'res', 'svc', 'path', 'bz')}
named = {}
for w in ways.values():
    t = w.get('tags', {})
    hw = t.get('highway')
    if hw not in CLS or t.get('area') == 'yes': continue
    pts = way_pts(w)
    if len(pts) < 2 or not visible(pts): continue
    c = CLS[hw]
    if t.get('name', '').startswith('Božidarevićeva'):
        c = 'bz'
    if c == 'path' and t.get('footway') in ('sidewalk', 'crossing'):
        continue
    for run in clip_runs(pts):
        roads[c].append(fmt(run))
    if t.get('name') and c != 'path':
        named.setdefault(t['name'], []).append(list(w['nodes']))

# ---------- natpisi ulica (uz cestu, najravniji dio, bez preklapanja) ----------
def chains(seglist):
    segs = [s[:] for s in seglist]
    out = []
    while segs:
        cur = segs.pop(0)
        changed = True
        while changed:
            changed = False
            for i, s in enumerate(segs):
                if s[0] == cur[-1]: cur += s[1:]
                elif s[-1] == cur[-1]: cur += s[::-1][1:]
                elif s[-1] == cur[0]: cur = s[:-1] + cur
                elif s[0] == cur[0]: cur = s[::-1][:-1] + cur
                else: continue
                segs.pop(i); changed = True; break
        out.append([P(*nodes[n]) for n in cur if n in nodes])
    return out

def resample(pts, step=4.0):
    out = [pts[0]]
    acc = 0.0
    for (x1, y1), (x2, y2) in zip(pts, pts[1:]):
        L = math.hypot(x2 - x1, y2 - y1)
        while acc + step <= L:
            acc += step
            f = acc / L
            out.append((x1 + (x2 - x1) * f, y1 + (y2 - y1) * f))
        acc -= L
    out.append(pts[-1])
    return out

def smooth(pts, n=6):
    out = []
    for i in range(len(pts)):
        a, b = max(0, i - n), min(len(pts), i + n + 1)
        out.append((sum(p[0] for p in pts[a:b]) / (b - a), sum(p[1] for p in pts[a:b]) / (b - a)))
    out[0], out[-1] = pts[0], pts[-1]
    return out

PIN_BOXES = [(700 - 30, 310 - 40, 700 + 250, 310 + 40),   # pin + natpis (desktop, desno)
             (700 - 110, 310 - 95, 700 + 110, 310 + 10)]  # natpis iznad pina (mobitel)
placed = []      # (pts) već postavljenih natpisa
def free(pts):
    for x, y in pts[::3]:
        if not (24 <= x <= W - 24 and 22 <= y <= H - 22): return False
        for bx1, by1, bx2, by2 in PIN_BOXES + ILL_BOXES:
            if bx1 <= x <= bx2 and by1 <= y <= by2: return False
        for q in placed:
            for qx, qy in q[::3]:
                if abs(qx - x) < 18 and abs(qy - y) < 16: return False
    return True

def best_window(chs, L, prefer):
    best = None
    for ch in chs:
        rs = resample(ch)
        n = int(L / 4)
        if len(rs) <= n: continue
        for s in range(0, len(rs) - n, 3):
            win = rs[s:s + n + 1]
            if not free(win): continue
            turn = 0.0
            for (a, b, c) in zip(win, win[1:], win[2:]):
                a1 = math.atan2(b[1] - a[1], b[0] - a[0]); a2 = math.atan2(c[1] - b[1], c[0] - b[0])
                da = abs((a2 - a1 + math.pi) % (2 * math.pi) - math.pi)
                turn += da
            mx, my = win[len(win) // 2]
            dist = math.hypot((mx - prefer[0]) * 0.8, my - prefer[1])
            score = turn * 120 + dist * 0.25
            if best is None or score < best[0]:
                best = (score, win)
    return best[1] if best else None

ILL_BOXES = []
# ilustracije: žirafa u Maksimiru (zoološki vrt), matematika uz MIOC (XV. gimnazija)
def area_centroid(pts):
    """Težište zatvorenog poligona (po površini, ne prosjek vrhova)."""
    a = cx = cy = 0.0
    for (x1, y1), (x2, y2) in zip(pts, pts[1:] + pts[:1]):
        c = x1 * y2 - x2 * y1
        a += c; cx += (x1 + x2) * c; cy += (y1 + y2) * c
    return (cx / (3 * a), cy / (3 * a)) if abs(a) > 1e-9 else None

def find_center(filt, area=False):
    for e in d['elements']:
        t = e.get('tags', {})
        if filt(t):
            if e['type'] == 'node': return P(e['lat'], e['lon'])
            if e['type'] == 'way':
                pts = way_pts(e)
                if area and len(pts) > 3 and e['nodes'][0] == e['nodes'][-1]:
                    c = area_centroid(pts[:-1])
                    if c: return c
                return (sum(p[0] for p in pts) / len(pts), sum(p[1] for p in pts) / len(pts))
            if e['type'] == 'relation':
                rr = [p for ring in rings_from_relation(e) for p in ring]
                if rr: return (sum(p[0] for p in rr) / len(rr), sum(p[1] for p in rr) / len(rr))
    return None

zoo = find_center(lambda t: t.get('tourism') == 'zoo') or P(45.8220, 16.0219)
# MIOC = OSM way 352996710 „XV. gimnazija Zagreb" (Jordanovac 8); rezervna točka = njezino središte po Nominatimu
mioc = find_center(lambda t: t.get('amenity') == 'school' and t.get('name', '').startswith('XV. gimnazija'), area=True) or P(45.81952, 16.00715)
GX, GY = min(zoo[0], W - 80), max(min(zoo[1] - 115, H - 140), 40)   # žirafa stoji u parku, iznad Maksimirske
MX, MY = mioc[0], mioc[1] + 10   # kalkulator (π) stoji na školi (+10 ≈ 17 m južnije, na zgradama, da ruka ne dira pin); natpis odmah ispod
GMX, GMY, GMS = 924, 228, .85   # druga žirafa samo za mobitel: zapadni rub Maksimira (zeleno) unutar vidljivog pojasa (≈ x 412–988 na 390 px)
# Stadion Maksimir = glavni teren (OSM way 29574648, leisure=pitch, sport=soccer), rezervna točka 45.8188, 16.0179
stadion = find_center(lambda t: t.get('leisure') == 'pitch' and t.get('sport') == 'soccer' and t.get('access') == 'private' and t.get('surface') == 'grass', area=True) or P(45.8188, 16.0179)
SX, SY = stadion   # nogometaš stoji na terenu stadiona (iznad gumba „Upute do ordinacije")
SMX, SMY = 800, 385   # nogometaš za mobitel: stadion je izvan vidljivog pojasa (x ≈ 412–988); stoji na mirnom bloku između Klovićeve i Bukovačke, cijeli unutar pojasa, okrenut prema stadionu (ne na raskrižju velikih cesta)
ILL_BOXES += [(GX - 55, GY - 20, GX + 60, GY + 130), (MX - 50, MY - 52, MX + 50, MY + 66),
              (GMX - 50, GMY - 42, GMX + 55, GMY + 112),
              (SX - 58, SY - 63, SX + 74, SY + 58), (SMX - 50, SMY - 55, SMX + 64, SMY + 52)]

LABELS = [  # naziv u OSM-u, prikaz, veličina, preferirano mjesto
    ('Petrova ulica', 'Petrova ulica', 15, (520, 300)),
    ('Jordanovac', 'Jordanovac', 15, (700, 180)),
    ('Bukovačka cesta', 'Bukovačka cesta', 15, (860, 200)),
    ('Maksimirska cesta', 'Maksimirska cesta', 15, (700, 560)),
    ('Klovićeva ulica', 'Klovićeva', 12.5, (720, 360)),
]
defs, texts = [], []
for i, (osm, show, fs, pref) in enumerate(LABELS):
    if osm not in named:
        print('NEMA ulice u podacima:', osm); continue
    chs = chains(named[osm])
    L = len(show) * fs * 0.56 * 1.04 + 16
    win = best_window(chs, L, pref)
    if not win:
        print('nema mjesta za natpis:', show); continue
    if win[-1][0] < win[0][0]: win = win[::-1]
    placed.append(win)
    sm = smooth(win)
    defs.append(f'<path id="ml{i}" d="{fmt(sm[::2] + [sm[-1]])}"/>')
    cls = 'lmaj' if fs >= 15 else 'lmin'
    texts.append(f'<text class="{cls}" dy="0.36em"><textPath href="#ml{i}" startOffset="50%" text-anchor="middle">{show}</textPath></text>')

# natpis parka (vodoravno, kurziv) i zoo
park_lbl = f'<text class="lpark" x="{zoo[0] - 230:.0f}" y="{zoo[1] - 70:.0f}" text-anchor="middle">Park Maksimir</text>' if GX < W - 40 else ''

def zirafa(x, y, cls, extra='', sc=1):
    tr = f'translate({x:.0f} {y:.0f})' + (f' scale({sc})' if sc != 1 else '')
    return f'''<g class="m-ill {cls}" transform="{tr}">
  <title>Zoološki vrt u Maksimiru</title>
  <ellipse cx="0" cy="118" rx="44" ry="6" fill="#161D33" opacity=".12"/>
  <path d="M-30 70 L-30 116 M-18 72 L-16 116 M14 72 L12 116 M26 70 L28 116" stroke="#E2B43A" stroke-width="6" stroke-linecap="round"/>
  <path d="M-33 66 C-36 48 -20 42 0 44 C20 42 36 48 32 66 C30 78 -30 80 -33 66Z" fill="#F4CD4C"/>
  <path d="M30 56 Q44 54 46 70" stroke="#F4CD4C" stroke-width="3" fill="none" stroke-linecap="round"/>
  <circle cx="47" cy="72" r="3" fill="#161D33"/>
  <path d="M10 50 L24 -8 L36 -6 L26 52Z" fill="#F4CD4C"/>
  <path d="M16 -14 C14 -26 26 -32 38 -28 L50 -24 C56 -22 56 -12 50 -10 L36 -6 L24 -6 C18 -6 16 -10 16 -14Z" fill="#F4CD4C"/>
  <path d="M22 -28 L20 -38 M30 -30 L30 -40" stroke="#161D33" stroke-width="2.4" stroke-linecap="round"/>
  <circle cx="20" cy="-39" r="2.6" fill="#161D33"/><circle cx="30" cy="-41" r="2.6" fill="#161D33"/>
  <circle cx="34" cy="-20" r="2.2" fill="#161D33"/>
  <path d="M44 -14 Q48 -12 51 -15" stroke="#161D33" stroke-width="1.6" fill="none" stroke-linecap="round"/>
  <path d="M14 -20 Q8 -22 6 -16" stroke="#F4CD4C" stroke-width="5" stroke-linecap="round" fill="none"/>
  <g fill="#EE7A58"><circle cx="-18" cy="56" r="6"/><circle cx="-2" cy="64" r="5"/><circle cx="12" cy="55" r="5.5"/><circle cx="-24" cy="68" r="3.5"/>
  <circle cx="22" cy="22" r="3.6"/><circle cx="27" cy="6" r="3"/><circle cx="19" cy="38" r="3.4"/></g>{extra}
</g>'''
giraffe = zirafa(GX, GY, 'ill-d') + zirafa(GMX, GMY, 'ill-m', sc=GMS)

mathg = f'''<g class="m-ill" transform="translate({MX:.0f} {MY:.0f})">
  <title>XV. gimnazija (MIOC)</title>
  <ellipse cx="0" cy="52" rx="32" ry="5" fill="#161D33" opacity=".12"/>
  <g transform="rotate(-8)">
    <path d="M-14 44 L-16 54 M14 44 L16 54" stroke="#161D33" stroke-width="4" stroke-linecap="round"/>
    <path d="M-31 -6 Q-44 -14 -42 -28 M31 -6 Q44 2 44 -10" stroke="#2347B0" stroke-width="5" stroke-linecap="round" fill="none"/>
    <circle cx="-42" cy="-30" r="4.5" fill="#2347B0"/><circle cx="44" cy="-12" r="4.5" fill="#2347B0"/>
    <rect x="-30" y="-46" width="60" height="92" rx="10" fill="#2347B0"/>
    <rect x="-22" y="-38" width="44" height="28" rx="4" fill="#92D2B5"/>
    <text x="0" y="-15" text-anchor="middle" class="lpi">π</text>
    <circle cx="-14" cy="-31" r="1.8" fill="#161D33"/><circle cx="14" cy="-31" r="1.8" fill="#161D33"/>
    <g fill="#FFFDF8"><rect x="-21" y="-3" width="11" height="9" rx="2"/><rect x="-5.5" y="-3" width="11" height="9" rx="2"/><rect x="10" y="-3" width="11" height="9" rx="2"/>
    <rect x="-21" y="10" width="11" height="9" rx="2"/><rect x="-5.5" y="10" width="11" height="9" rx="2"/><rect x="10" y="10" width="11" height="9" rx="2"/>
    <rect x="-21" y="23" width="11" height="9" rx="2"/><rect x="-5.5" y="23" width="11" height="9" rx="2"/></g>
    <rect x="10" y="23" width="11" height="9" rx="2" fill="#EE7A58"/>
  </g>
  <text x="0" y="72" text-anchor="middle" class="lmioc">XV. gimnazija</text>
</g>'''

# Silueta nogometaša: obris iscrtan (prag, zatvaranje bijelih linija, praćenje ruba, zrcaljeno prema istoku)
# iz CC0 slike „PNG Soccer player silhouette, clipart“ (rawpixel.com, licenca CC0, pronađeno preko Openverse):
# https://images.rawpixel.com/image_png_1300/cHJpdmF0ZS9sci9pbWFnZXMvd2Vic2l0ZS8yMDIzLTA1L2pvYjk2NS1lbGVtZW50LTQzLXBfMi5wbmc.png
NOGOMETAS_D = 'M-7.4 -52.6Q-8.6 -53 -10.8 -52.8Q-12.9 -52.6 -13.9 -52.2Q-14.9 -51.8 -15.5 -51.2Q-16.2 -50.6 -16.6 -49.4Q-17 -48.3 -16.9 -46.5Q-16.8 -44.6 -17 -43.7Q-17.2 -42.8 -18.2 -43Q-19.2 -43.2 -20 -42.1Q-20.8 -41 -24.5 -41.3Q-28.2 -41.6 -29.9 -40Q-31.6 -38.3 -32.6 -37.8Q-33.5 -37.3 -35.6 -37Q-37.7 -36.7 -39.8 -36Q-41.8 -35.3 -45.7 -31.4Q-49.6 -27.5 -50.9 -27.2Q-52.2 -26.9 -52.8 -26.1Q-53.4 -25.3 -53.4 -24.6Q-53.4 -23.9 -53.1 -23.1Q-52.8 -22.2 -52 -21.8Q-51.2 -21.4 -49.9 -21.8Q-48.5 -22.2 -48.1 -22.7Q-47.7 -23.1 -47.4 -24.4Q-47.1 -25.7 -46.7 -26.1Q-46.3 -26.5 -43.4 -27.9Q-40.4 -29.4 -39.4 -30.3Q-38.4 -31.2 -36 -31.4Q-33.7 -31.6 -31.5 -31.2Q-29.4 -30.8 -28.7 -27.8Q-28 -24.9 -27.3 -23.8Q-26.5 -22.7 -26.6 -19.2Q-26.8 -15.7 -26.1 -15.1Q-25.5 -14.5 -25.5 -13.6Q-25.5 -12.7 -26 -11.9Q-26.5 -11 -26.6 -9.7Q-26.8 -8.4 -26.6 -7.6Q-26.5 -6.8 -25.9 -6.7Q-25.3 -6.6 -25.3 -4.9Q-25.3 -3.3 -25 -2.3Q-24.7 -1.3 -24 -0.1Q-23.3 1 -22.5 1.7Q-21.7 2.4 -21.7 2.9Q-21.7 3.4 -22 3.5Q-22.3 3.6 -20.5 5.7Q-18.8 7.7 -18.1 9Q-17.4 10.3 -17.2 11.4Q-17 12.4 -16.2 12.4Q-15.3 12.4 -13.7 14.8Q-12.1 17.3 -12.1 17.8Q-12.1 18.3 -14.9 20.1Q-17.8 21.9 -19.1 23.9Q-20.4 25.8 -23.6 29.4Q-26.8 32.9 -29 33.8Q-31.2 34.6 -31.3 35.8Q-31.4 37 -31.6 37.1Q-31.8 37.2 -31.5 38.1Q-31.2 39.1 -30.1 39.9Q-29 40.7 -29 41.8Q-29 42.9 -28.4 43.3Q-27.8 43.7 -27.3 44.9Q-26.8 46 -25.6 46.5Q-24.5 47 -23 47Q-21.5 47 -21.5 46.7Q-21.5 46.4 -22.2 45.8Q-22.9 45.2 -23.1 44.7Q-23.3 44.1 -23.4 42.1Q-23.5 40.1 -22.4 37.2Q-21.3 34.4 -16.7 31.4Q-12.1 28.5 -11.7 28.1Q-11.3 27.7 -10.8 26.2Q-10.3 24.8 -9 23.9Q-7.8 23 -6.3 22.3Q-4.8 21.5 -3.9 20.3Q-3.1 19.1 -3 17.2Q-2.9 15.2 -4.2 11.1Q-5.6 6.9 -5.6 6Q-5.6 5 -5.4 4.8Q-5.2 4.6 -4.6 4.6Q-3.9 4.6 -2.7 5.4Q-1.5 6.1 2.3 6.6Q6 7.1 6.2 7.8Q6.4 8.5 7.1 9.1Q7.7 9.7 9.6 10.8Q11.5 12 15.8 12.9Q20.1 13.8 23.7 14.9Q27.2 16 28 16.5Q28.8 16.9 29.5 18.3Q30.1 19.7 31.1 20.5Q32.1 21.3 33.1 21.3Q34.1 21.3 34.3 20.6Q34.6 19.9 35.6 19.4Q36.6 18.9 36.6 18.3Q36.6 17.7 37.8 16.5Q39 15.2 39.6 15.1Q40.3 15 40.3 14.4Q40.3 13.8 40.6 13.5Q40.9 13.2 41.6 13.1Q42.3 13 42.4 11.9Q42.5 10.7 43.1 10.5Q43.7 10.3 43.7 9.2Q43.7 8.1 43.6 7.8Q43.5 7.5 43.1 7.4Q42.7 7.3 41.8 8Q40.9 8.7 37.8 9.7Q34.8 10.7 33.3 11.1Q31.9 11.4 30.5 11.3Q29.1 11.2 23.6 7.8Q18.1 4.4 16.5 4.2Q15 4 12.9 2.7Q10.7 1.4 8.5 -0.5Q6.2 -2.3 4.2 -3.3Q2.2 -4.3 0.5 -5.7Q-1.1 -7.2 -5.8 -9.6Q-10.5 -12.1 -10.8 -13.7Q-11.1 -15.3 -10.7 -16.6Q-10.3 -18 -9.9 -20.8Q-9.6 -23.7 -6.1 -22.9Q-2.5 -22 -1.3 -20.9Q-0.1 -19.8 0.8 -19.4Q1.8 -19 2.9 -19.1Q4 -19.2 4.8 -19.6Q5.6 -20 7.7 -20Q9.7 -20 10.8 -18.9Q11.9 -17.8 12.7 -18Q13.4 -18.2 13.3 -20.1Q13.2 -22 11.9 -23.8Q10.7 -25.5 9.3 -25.1Q7.9 -24.7 6 -24.7Q4.2 -24.7 2.2 -25.5Q0.1 -26.3 -0.6 -26.3Q-1.3 -26.3 -1.3 -26.6Q-1.3 -26.9 -2.6 -27.9Q-3.9 -29 -4.6 -30.2Q-5.2 -31.4 -6.6 -32.8Q-8 -34.3 -7.8 -35.6Q-7.6 -36.9 -7.1 -36.9Q-6.6 -36.9 -5.9 -37.9Q-5.2 -38.9 -4.3 -39.2Q-3.5 -39.4 -3.7 -40.9Q-3.9 -42.4 -3.5 -42.8Q-3.1 -43.2 -3.2 -45.4Q-3.3 -47.5 -3.1 -48Q-2.9 -48.5 -4.6 -50.4Q-6.2 -52.2 -7.4 -52.6Z'

def lopta(bx, by, r, uid):
    """Klasična nogometna lopta (krnji ikozaedar gledan na peterokut): crni peterokut u sredini, iz njegovih
    vrhova šavovi do pet rubnih peterokuta (odrezanih krugom lopte), šavovi šesterokuta među njima, tamni obrub."""
    N = '#161D33'
    def tocka(kut, d):
        return (bx + d * math.cos(math.radians(kut)), by + d * math.sin(math.radians(kut)))
    def vrhovi(c, rr, rot):
        return [(c[0] + rr * math.cos(math.radians(rot + 72 * k)), c[1] + rr * math.sin(math.radians(rot + 72 * k))) for k in range(5)]
    poly = lambda v: 'M' + ' L'.join(f'{x:.2f} {y:.2f}' for x, y in v) + 'Z'
    R, Rv, Dv = r * .3, r * .26, r * .88                      # središnji, rubni peterokut, udaljenost rubnih
    sredina = vrhovi((bx, by), R, -90)
    rubni = [vrhovi(tocka(-90 + 72 * i, Dv), Rv, 90 + 72 * i) for i in range(5)]
    sav = ''
    for i in range(5):
        p, q = sredina[i], rubni[i][0]                         # šav od vrha središnjeg do unutarnjeg vrha rubnog
        sav += f'M{p[0]:.2f} {p[1]:.2f} L{q[0]:.2f} {q[1]:.2f}'
        nxt = rubni[(i + 1) % 5]                               # šav šesterokuta između dva susjedna rubna peterokuta
        u = min(rubni[i], key=lambda v: math.dist(v, tocka(-54 + 72 * i, r)))
        w = min(nxt, key=lambda v: math.dist(v, tocka(-54 + 72 * i, r)))
        sav += f'M{u[0]:.2f} {u[1]:.2f} L{w[0]:.2f} {w[1]:.2f}'
    return (f'<clipPath id="lopta-{uid}"><circle cx="{bx}" cy="{by}" r="{r}"/></clipPath>'
            f'<circle cx="{bx}" cy="{by}" r="{r}" fill="#FFFDF8"/>'
            f'<g clip-path="url(#lopta-{uid})"><path d="{"".join(poly(v) for v in rubni)}" fill="{N}"/>'
            f'<path d="{sav}" stroke="{N}" stroke-width="{r * .07:.2f}" stroke-linecap="round" fill="none"/></g>'
            f'<path d="{poly(sredina)}" fill="{N}"/>'
            f'<circle cx="{bx}" cy="{by}" r="{r - r * .05:.2f}" fill="none" stroke="{N}" stroke-width="{r * .1:.2f}"/>')

def figura_nogometasa(uid):
    """Nogometaš u udarcu, okrenut prema istoku; lopta pred stopalom; stopalo stajne noge na y≈47."""
    N = '#161D33'
    return (f'<g transform="translate(5 0)"><ellipse cx="-12" cy="48" rx="30" ry="4" fill="{N}" opacity=".12"/>'
            f'<path d="{NOGOMETAS_D}" fill="{N}"/>' + lopta(52.5, 0.5, 7.5, uid) + '</g>')

def nogometas(x, y, cls, sc=1):
    """Silueta nogometaša kod Stadiona Maksimir."""
    tr = f'translate({x:.0f} {y:.0f})' + (f' scale({sc})' if sc != 1 else '')
    return f'<g class="m-ill {cls}" transform="{tr}"><title>Stadion Maksimir</title>{figura_nogometasa(cls)}</g>'
stadiong = nogometas(SX, SY, 'ill-d', sc=.95) + nogometas(SMX, SMY, 'ill-m', sc=.85)

svg = f'''<svg class="mapsvg" viewBox="0 0 {W} {H}" preserveAspectRatio="xMidYMid slice" aria-hidden="true">
  <defs>{''.join(defs)}</defs>
  <rect width="{W}" height="{H}" class="m-bg"/>
  <g class="m-resi">{''.join(f'<path d="{p}"/>' for p in areas['resi'])}</g>
  <g class="m-park">{''.join(f'<path d="{p}"/>' for p in areas['park'])}</g>
  <g class="m-pitch">{''.join(f'<path d="{p}"/>' for p in areas['pitch'])}</g>
  <g class="m-water">{''.join(f'<path d="{p}"/>' for p in areas['water'])}</g>
  <g class="m-path">{''.join(f'<path d="{p}"/>' for p in roads['path'])}</g>
  <g class="m-svc">{''.join(f'<path d="{p}"/>' for p in roads['svc'])}</g>
  <g class="m-res-c">{''.join(f'<path d="{p}"/>' for p in roads['res'])}</g>
  <g class="m-ter-c">{''.join(f'<path d="{p}"/>' for p in roads['ter'])}</g>
  <g class="m-maj-c">{''.join(f'<path d="{p}"/>' for p in roads['maj'])}</g>
  <g class="m-res">{''.join(f'<path d="{p}"/>' for p in roads['res'])}</g>
  <g class="m-ter">{''.join(f'<path d="{p}"/>' for p in roads['ter'])}</g>
  <g class="m-maj">{''.join(f'<path d="{p}"/>' for p in roads['maj'])}</g>
  <g class="m-bz">{''.join(f'<path d="{p}"/>' for p in roads['bz'])}</g>
  {giraffe}
  {mathg}
  {stadiong}
  <g class="m-txt">{''.join(texts)}{park_lbl}</g>
</svg>
'''
svg = re.sub(r'(\d+\.\d)0+(?=\D)', r'\1', svg)
open(OUT, 'w', encoding='utf-8', newline='\n').write(svg)
print('karta.svg', len(svg) // 1024, 'KB;', 'ulice:', {k: len(v) for k, v in roads.items()}, 'povrsine:', {k: len(v) for k, v in areas.items()})
