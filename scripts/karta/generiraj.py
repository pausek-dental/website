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
SMX, SMY = 905, 430   # nogometaš za mobitel: stadion je izvan vidljivog pojasa (x ≈ 412–988), pa stoji na istočnom rubu, prema stadionu
ILL_BOXES += [(GX - 55, GY - 20, GX + 60, GY + 130), (MX - 50, MY - 52, MX + 50, MY + 66),
              (GMX - 50, GMY - 42, GMX + 55, GMY + 112),
              (SX - 45, SY - 66, SX + 76, SY + 68), (SMX - 38, SMY - 57, SMX + 64, SMY + 58)]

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

def figura_nogometasa():
    """Nogometaš u udarcu iz voleja, okrenut prema istoku (y prema dolje), ishodište u kuku.
    Kostur s pravim proporcijama; udovi su listoliki potezi kista sa šiljastim krajevima;
    iza noge tri traga zamaha u bojama palete; bijela lopta pred stopalom."""
    N, COR, SKY, MINT = '#161D33', '#EE7A58', '#6FA6E2', '#4FB58A'
    def P(p, a, l):
        r = math.radians(a); return (p[0] + l * math.cos(r), p[1] + l * math.sin(r))
    f = lambda p: f'{p[0]:.1f} {p[1]:.1f}'
    def seg(p, q, w0, w1, bulge=0, n=14, bend=0):
        # potez od p do q: širina w0 -> w1, bulge = zadebljanje u sredini, bend = zakrivljenost
        dx, dy = q[0] - p[0], q[1] - p[1]; d = math.hypot(dx, dy); nx, ny = -dy / d, dx / d
        c = ((p[0] + q[0]) / 2 + nx * bend, (p[1] + q[1]) / 2 + ny * bend)
        pts = []
        for i in range(n + 1):
            t = i / n; a, b, cc = (1 - t) ** 2, 2 * (1 - t) * t, t * t
            pts.append((a * p[0] + b * c[0] + cc * q[0], a * p[1] + b * c[1] + cc * q[1]))
        L, R = [], []
        for i, (x, y) in enumerate(pts):
            j, k = min(i + 1, n), max(i - 1, 0)
            ddx, ddy = pts[j][0] - pts[k][0], pts[j][1] - pts[k][1]; dd = math.hypot(ddx, ddy)
            ux, uy = -ddy / dd, ddx / dd; t = i / n
            w = (w0 + (w1 - w0) * t + bulge * math.sin(math.pi * t)) / 2
            L.append((x + ux * w, y + uy * w)); R.append((x - ux * w, y - uy * w))
        return 'M' + ' L'.join(f(p) for p in L + R[::-1]) + 'Z'
    def circ(p, r):
        return f'M{p[0]-r:.1f} {p[1]:.1f}a{r:.1f} {r:.1f} 0 1 0 {2*r:.1f} 0a{r:.1f} {r:.1f} 0 1 0 {-2*r:.1f} 0Z'
    # kostur
    H = (0, 0); Nk = P(H, -110, 25); HEAD = P(Nk, -102, 9.5); S = P(Nk, 70, 3)
    K1 = P(H, -18, 21); F1 = P(K1, -30, 20); T1 = P(F1, -38, 6)      # noga koja puca
    K2 = P(H, 108, 21); A2 = P(K2, 82, 20); T2 = P(A2, 2, 8)          # stajna noga
    E1 = P(S, -175, 12); W1 = P(E1, -150, 11)                          # stražnja ruka
    E2 = P(S, -15, 11); W2 = P(E2, -75, 10)                            # prednja ruka
    BALL = P(T1, -30, 8.5)
    d = [seg(Nk, H, 9, 7, 4, bend=-2),
         seg(H, K1, 6, 5, 3, bend=-1.5), seg(K1, F1, 5, 2.5, 2.5, bend=1), seg(F1, T1, 3, 1, 1.5),
         seg(H, K2, 6, 5, 3, bend=1.5), seg(K2, A2, 5, 2.5, 2.5, bend=-1), seg(A2, T2, 3, 1, 1.5),
         seg(S, E1, 4, 3, 2, bend=-1), seg(E1, W1, 3, .6, 1.8, bend=1),
         seg(S, E2, 4, 3, 2, bend=1), seg(E2, W2, 3, .6, 1.8, bend=-1),
         circ(H, 4), circ(K1, 2.6), circ(K2, 2.6), circ(E1, 1.7), circ(E2, 1.7), circ(S, 3.5),
         circ(F1, 1.4), circ(A2, 1.4), circ(HEAD, 6.5)]
    trag = ''.join(f'<path d="{seg((2, 18 + o), (F1[0] - 4, F1[1] + 5 + o * .6), .5, 3.2, 1, bend=7)}" fill="{c}"/>'
                   for c, o in [(COR, 0), (SKY, 5), (MINT, 10)])
    pent = 'M' + ' L'.join(f(P(BALL, -90 + 72 * i, 2.7)) for i in range(5)) + 'Z'
    return (f'<ellipse cx="2" cy="48" rx="28" ry="4" fill="{N}" opacity=".12"/>' + trag +
            f'<path d="{"".join(d)}" fill="{N}"/>'
            f'<circle cx="{BALL[0]:.1f}" cy="{BALL[1]:.1f}" r="6.5" fill="#FFFDF8" stroke="{N}" stroke-width="1.8"/>'
            f'<path d="{pent}" fill="{N}"/>')

def nogometas(x, y, cls, sc=1):
    """Silueta nogometaša (potezi kista) kod Stadiona Maksimir."""
    tr = f'translate({x:.0f} {y:.0f})' + (f' scale({sc})' if sc != 1 else '')
    return f'<g class="m-ill {cls}" transform="{tr}"><title>Stadion Maksimir</title>{figura_nogometasa()}</g>'
stadiong = nogometas(SX, SY, 'ill-d', sc=1.3) + nogometas(SMX, SMY, 'ill-m', sc=1.1)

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
