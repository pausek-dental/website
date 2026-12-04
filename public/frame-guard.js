/* Zaštita od clickjackinga dok nema HTTP zaglavlja (GitHub Pages ih ne može slati):
   ako je stranica učitana u tuđem okviru, sakrij sadržaj i pokušaj izaći iz okvira.
   Vanjska datoteka (ne inline) jer CSP ne dopušta inline skripte. */
if (window.top !== window.self) {
  document.documentElement.style.display = 'none';
  try { window.top.location = window.self.location.href; } catch (e) {}
}
