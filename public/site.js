(function(){
  var reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;

  // --- mozaik: zubi (FDI oznake) ---
  // [simbol, boja zuba, pozadina, FDI broj, gornja čeljust = okrenut]
  var tiles = [
    ['incisor','paper','cobalt','11',1],['canine','cobalt','butter','13',1],['premolar','paper','coral','14',1],['molar','ink','mint','16',1],
    ['molar','mint','ink','46',0],['incisor','cobalt','blush','41',0],['word','cobalt','','Od'],['canine','coral','paper','43',0],
    ['premolar','butter','cobalt','35',0],['word','ink','','1994.'],['molar','paper','coral','36',0],['incisor','ink','butter','21',1]
  ];
  var m = document.getElementById('mosaic');
  if (m) tiles.forEach(function(t,i){
    var el = document.createElement('div');
    el.className = 't' + (t[0]==='word' ? ' word m-hide' : '') + (t[4] ? ' flip' : '') + (i>=10 ? ' m-hide' : '');
    el.style.background = 'var(--' + (t[0]==='word' ? t[1] : t[2]) + ')';
    el.style.animationDelay = (0.15 + i*0.06) + 's';
    if (t[0]==='word'){ el.innerHTML = '<span>' + t[3] + '</span>'; }
    else {
      el.style.color = 'var(--' + t[1] + ')';
      el.innerHTML = '<svg viewBox="0 0 100 100"><use href="#t-' + t[0] + '" fill="currentColor"/></svg>';
    }
    m.appendChild(el);
  });
  // animacije rade samo dok je dio stranice vidljiv (Safari inače troši vrijeme i dok scrollate drugdje)
  // vidljivost se prati samo u skripti (svojstvo _vid), bez klasa na stranici: promjena klase usred scrolla
  // tjera Safari da preračuna cijeli dio stranice, što je stvaralo trzaj kod usluga
  var vidljivo = function(el){ return el && el._vid !== false && !document.hidden; };
  // WCAG 2.2.2: samopokretni pokret mora stati unutar 5 s. Tri skoka (1., 2., 3. s; zadnji se vrati do ~4,5 s),
  // a niz se ne nastavlja kasnije: računa se stvarno vrijeme od prvog skoka. Poslije samo prijelaz mišem / dodir.
  if (m && !reduce){
    var nm = 0, tm = 0, im = setInterval(function(){
      if (tm && Date.now() - tm > 2500) { clearInterval(im); return; }
      if (!vidljivo(m)) return;
      if (!tm) tm = Date.now();
      if (++nm > 3) { clearInterval(im); return; }
      var c = m.querySelectorAll('.t:not(.word)'), el = c[Math.floor(Math.random()*c.length)];
      el.classList.add('bump'); setTimeout(function(){ el.classList.remove('bump'); }, 900);
    }, 1000);
  }

  // --- zubi: gornji (16–26) i donji (46–36) red, FDI ---
  var U = [['molar',16],['premolar',15],['premolar',14],['canine',13],['incisor',12],['incisor',11],['incisor',21],['incisor',22],['canine',23],['premolar',24],['premolar',25],['molar',26]];
  var L = [['molar',46],['premolar',45],['premolar',44],['canine',43],['incisor',42],['incisor',41],['incisor',31],['incisor',32],['canine',33],['premolar',34],['premolar',35],['molar',36]];
  var all = [];
  [['smile-u',U],['smile-l',L]].forEach(function(r){
    var box = document.getElementById(r[0]);
    if (!box) return;
    r[1].forEach(function(t){
      var d = document.createElement('div');
      d.className = 'tooth';
      d.innerHTML = '<svg viewBox="0 0 100 100"><use href="#t-' + t[0] + '" fill="currentColor"/></svg><b>' + t[1] + '</b>';
      box.appendChild(d); all.push(d);
    });
  });
  if (all.length && !reduce){
    var k = 0;
    var smile = document.getElementById('smile-u');
    // jedan val preko svih zubi: 24 × 150 ms = 3,6 s, zadnji se vrati do ~4,6 s — WCAG 2.2.2 (< 5 s);
    // ako sekcija izađe iz prikaza usred vala, val se ne nastavlja (stvarno vrijeme od prvog zuba)
    var tz = 0, iz = setInterval(function(){ if (k >= all.length || (tz && Date.now() - tz > 3500)) { clearInterval(iz); return; } if (!vidljivo(smile && smile.closest('section'))) return; if (!tz) tz = Date.now(); var el = all[k++]; el.classList.add('bump'); setTimeout(function(){ el.classList.remove('bump'); }, 450); }, 150);
  }

  // --- radno vrijeme uživo (Europe/Zagreb) ---
  function zg(){
    var p = new Intl.DateTimeFormat('en-GB',{timeZone:'Europe/Zagreb',weekday:'short',hour:'2-digit',minute:'2-digit',hour12:false}).formatToParts(new Date());
    var o = {}; p.forEach(function(x){ o[x.type]=x.value; });
    var d = {Sun:0,Mon:1,Tue:2,Wed:3,Thu:4,Fri:5,Sat:6}[o.weekday];
    return {d:d, min:(+o.hour%24)*60 + (+o.minute)};
  }
  function upd(){
    var n = zg();
    var row = document.querySelector('#hours [data-d="' + n.d + '"]');
    document.querySelectorAll('#hours .today').forEach(function(r){ r.classList.remove('today'); });
    if (row) row.classList.add('today');
  }
  if (document.getElementById('hours')){ upd(); setInterval(upd, 60000); }

  // --- intervali (mozaik, osmijeh) rade samo dok je njihov dio na ekranu ---
  if ('IntersectionObserver' in window){
    // osmijeh kreće tek kad je dobrim dijelom na ekranu (-15 %), ne već dok iznad njega ulaze usluge
    var vo = new IntersectionObserver(function(es){ es.forEach(function(e){ e.target._vid = e.isIntersecting; }); }, {rootMargin:'-15% 0px'});
    var su = document.getElementById('smile-u');
    if (m) vo.observe(m);
    if (su && su.closest('section')) vo.observe(su.closest('section'));
  }

  // --- header pri scrollu, otkrivanje sekcija ---
  var hdr = document.getElementById('hdr');
  var sc = false;
  addEventListener('scroll', function(){ var v = scrollY > 8; if (v !== sc){ sc = v; hdr.classList.toggle('scrolled', v); } }, {passive:true});
  if ('IntersectionObserver' in window && !reduce){
    var io = new IntersectionObserver(function(es){ es.forEach(function(e){ if (e.isIntersecting){ e.target.classList.add('in'); io.unobserve(e.target); } }); }, {threshold:0, rootMargin:'0px 0px -6% 0px'});
    document.querySelectorAll('.rv').forEach(function(el){ io.observe(el); });
  } else { document.querySelectorAll('.rv').forEach(function(el){ el.classList.add('in'); }); }

  var mb = document.getElementById('menu-btn'), mn = document.getElementById('mnav');
  function setMenu(o){
    hdr.classList.toggle('open', o); document.documentElement.classList.toggle('menu-open', o);
    mb.setAttribute('aria-expanded', String(o)); mb.setAttribute('aria-label', o ? 'Zatvori izbornik' : 'Otvori izbornik');
  }
  addEventListener('keydown', function(e){ if (e.key === 'Escape' && hdr.classList.contains('open')){ setMenu(false); mb.focus(); } });
  matchMedia('(min-width: 961px)').addEventListener('change', function(e){ if (e.matches) setMenu(false); });
  mb.addEventListener('click', function(){ setMenu(!hdr.classList.contains('open')); });
  // izbornik zatvaramo samo za skok unutar iste stranice (#usluge…); za drugu stranicu ostaje otvoren dok se ona ne učita — bez „štucanja"
  mn.querySelectorAll('a').forEach(function(a){ a.addEventListener('click', function(){ if (a.pathname === location.pathname) setMenu(false); }); });
  addEventListener('pageshow', function(e){ if (e.persisted) setMenu(false); });

  document.getElementById('god').textContent = new Date().getFullYear();
})();
