// api/utils/zeton.js
// Prijava se hrani v piškotku httpOnly, da ga JavaScript na strani ne more prebrati.
// Žeton nosi tudi različico seje (uporabnik.sejaVerzija): ob spremembi gesla se ta poveča,
// zato vse prej izdane prijave (npr. na tuji napravi ali ukradeni piškotek) prenehajo veljati.
import jwt from "jsonwebtoken";

export const PISKOTEK = "piflar_zeton";
const TRAJANJE_S = 7 * 24 * 60 * 60; // 7 dni
const ALGORITEM = "HS256";

export const verzijaSeje = (uporabnik) => uporabnik?.sejaVerzija ?? 0;

const varenPiskotek = (req) => Boolean(req?.secure) || process.env.NODE_ENV === "production";

export function nastaviPrijavo(res, uporabnik) {
  const zeton = jwt.sign(
    { sub: String(uporabnik._id), v: verzijaSeje(uporabnik) },
    process.env.JWT_SECRET,
    { expiresIn: TRAJANJE_S, algorithm: ALGORITEM }
  );
  res.cookie(PISKOTEK, zeton, {
    httpOnly: true,
    sameSite: "lax",
    secure: varenPiskotek(res.req),
    maxAge: TRAJANJE_S * 1000,
    path: "/",
  });
}

export function pobrisiPrijavo(res) {
  res.clearCookie(PISKOTEK, { path: "/", httpOnly: true, sameSite: "lax", secure: varenPiskotek(res.req) });
}

// Vrne { id, v } (id uporabnika in različico seje) ali null, če žetona ni ali ni veljaven
export function preberiZeton(req) {
  const piskotki = Object.fromEntries(
    (req.headers.cookie ?? "")
      .split(";")
      .map((p) => {
        const i = p.indexOf("=");
        return i < 0 ? [p.trim(), ""] : [p.slice(0, i).trim(), p.slice(i + 1).trim()];
      })
      .filter(([k, v]) => k && v)
      .map(([k, v]) => {
        try {
          return [k, decodeURIComponent(v)];
        } catch {
          return [k, ""];
        }
      })
  );
  const zeton = piskotki[PISKOTEK];
  if (!zeton) return null;
  try {
    const { sub, v } = jwt.verify(zeton, process.env.JWT_SECRET, { algorithms: [ALGORITEM] });
    if (typeof sub !== "string" || !/^[a-f0-9]{24}$/i.test(sub)) return null;
    return { id: sub, v: Number.isInteger(v) ? v : 0 };
  } catch {
    return null;
  }
}
