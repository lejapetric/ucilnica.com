// api/utils/admin.js
// Kdo je admin: e-naslovi v spremenljivki ADMIN_EMAIL (na Railwayu), ločeni z vejico.
//   ADMIN_EMAIL=leja@primer.si,drugi@primer.si
// Račun mora imeti potrjen e-naslov, sicer bi lahko kdorkoli registriral admin e-naslov.
// Bere se ob vsakem klicu, da sprememba na Railwayu velja po ponovnem zagonu, testi pa jo lahko nastavijo.
export function adminEmaili() {
  return new Set(
    String(process.env.ADMIN_EMAIL ?? "")
      .split(",")
      .map((e) => e.trim().toLowerCase())
      .filter(Boolean)
  );
}

export function jeAdmin(uporabnik) {
  if (!uporabnik?.email || uporabnik.emailPotrjen === false || uporabnik.blokiran) return false;
  return adminEmaili().has(String(uporabnik.email).toLowerCase());
}
