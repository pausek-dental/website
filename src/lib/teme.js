// Teme novosti (polje „Tema" u CMS-u) i boje (polje „Boja").
// Tema = gotov predložak: boja podloge (zaglavlje članka, kartica u Novostima, traka na naslovnici),
// naglasak u tekstu (inicijal, pločica navodnika), zadana oznaka i četiri pločice u stilu mozaika zubi.
// Pločica: [simbol iz Sprite.astro, podloga, crtež (currentColor), --ib, --id] — sve su imena CSS varijabli.

export const TEME = {
  blagdani: {
    naziv: 'Božić i Nova godina', boja: 'crvena', inicijal: 'b-crvena', navodnik: 'b-jela', oznaka: 'Čestitka',
    plocice: [
      ['b-jelka', 'paper', 'b-zelena', 'b-crvena', 'b-medenjak'],
      ['b-kapa', 'b-zelena', 'paper', 'b-crvena', 'paper'],
      ['b-poklon', 'b-medenjak', 'b-crvena', 'paper', 'paper'],
      ['b-zvijezda', 'b-jela', 'b-zlatna', 'b-zlatna', 'b-jela'],
    ],
  },
  uskrs: {
    naziv: 'Uskrs', boja: 'lila', inicijal: 'coral', navodnik: 'b-zelena', oznaka: 'Čestitka',
    plocice: [
      ['u-jaje', 'butter', 'blush', 'cobalt', 'paper'],
      ['u-zec', 'mint', 'paper', 'blush', 'ink'],
      ['u-tulipan', 'paper', 'coral', 'coral', 'b-zelena'],
      ['u-pile', 'cobalt', 'butter', 'coral', 'ink'],
    ],
  },
  popust: {
    naziv: 'Popust / akcija', boja: 'tamna', inicijal: 'coral', navodnik: 'coral', oznaka: 'Akcija',
    plocice: [
      ['p-postotak', 'butter', 'ink', 'ink', 'ink'],
      ['p-etiketa', 'paper', 'coral', 'paper', 'ink'],
      ['p-kutnjak', 'cobalt', 'paper', 'butter', 'ink'],
      ['p-znacka', 'coral', 'butter', 'butter', 'ink'],
    ],
  },
  obavijest: {
    naziv: 'Obavijest (radno vrijeme, zatvoreno)', boja: 'mint', inicijal: 'cobalt', navodnik: 'cobalt', oznaka: 'Obavijest',
    plocice: [
      ['o-sat', 'cobalt', 'paper', 'butter', 'ink'],
      ['o-kalendar', 'butter', 'paper', 'coral', 'ink'],
      ['o-info', 'coral', 'paper', 'ink', 'ink'],
      ['o-kutnjak', 'ink', 'paper', 'butter', 'ink'],
    ],
  },
  ljeto: {
    naziv: 'Ljeto / godišnji odmor', boja: 'plava', inicijal: 'coral', navodnik: 'cobalt', oznaka: 'Obavijest',
    plocice: [
      ['l-sunce', 'butter', 'coral', 'coral', 'coral'],
      ['l-val', 'mint', 'cobalt', 'cobalt', 'cobalt'],
      ['l-suncobran', 'paper', 'coral', 'paper', 'ink'],
      ['l-sladoled', 'blush', 'paper', 'b-medenjak', 'coral'],
    ],
  },
};

// Boje podloge. tamna: true = na njoj ide bijeli tekst.
export const BOJE = {
  zuta: { var: 'butter', tamna: false },
  koraljna: { var: 'coral', tamna: false },
  mint: { var: 'mint', tamna: false },
  ruzicasta: { var: 'blush', tamna: false },
  lila: { var: 't-lila', tamna: false },
  plava: { var: 'cobalt', tamna: true },
  crvena: { var: 'b-crvena', tamna: true },
  zelena: { var: 'b-zelena', tamna: true },
  tamna: { var: 'ink', tamna: true },
};

// Sve što predložak treba za jednu novost: tema (ili null), boja (ili null = uobičajena boja mjesta),
// klase za omotač i stil s naglascima za tekst članka.
export function izgledNovosti(data) {
  const tema = TEME[data.tema] ?? null;
  const boja = data.boja && data.boja !== 'automatska' && BOJE[data.boja] ? data.boja : (tema?.boja ?? null);
  const klase = [
    tema ? `tematska tema-${data.tema}` : '',
    boja ? `boja boja-${boja}${BOJE[boja].tamna ? ' na-tamnom' : ''}` : '',
  ].filter(Boolean).join(' ');
  const naglasak = tema ? `--ini:var(--${tema.inicijal});--nav:var(--${tema.navodnik})` : '';
  return { tema, boja, klase, naglasak, plocice: tema?.plocice ?? [] };
}
