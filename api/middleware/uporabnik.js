// api/middleware/uporabnik.js
import Uporabnik from "../models/uporabnik.js";
import { bazaPovezana, razlogBrezBaze } from "../db.js";
import { preberiZeton, verzijaSeje } from "../utils/zeton.js";
import { jeAdmin } from "../utils/admin.js";

// Nastavi req.uporabnik (ali null za gosta) na vsaki API zahtevi
export async function naloziUporabnika(req, res, next) {
  req.uporabnik = null;
  if (!bazaPovezana()) return next();
  const zeton = preberiZeton(req);
  if (zeton) {
    const uporabnik = await Uporabnik.findById(zeton.id);
    // Prijava, izdana pred zadnjo spremembo gesla, ne velja več; blokiran račun ni prijavljen
    if (uporabnik && verzijaSeje(uporabnik) === zeton.v && !uporabnik.blokiran) req.uporabnik = uporabnik;
  }
  // Odgovori prijavljenemu so osebni: ne sme jih shraniti noben vmesni predpomnilnik
  if (req.uporabnik || zeton) res.setHeader("Cache-Control", "private, no-store");
  next();
}

export function zahtevajPrijavo(req, res, next) {
  if (!req.uporabnik) return res.status(401).json({ message: "Za to se moraš prijaviti." });
  next();
}

export function zahtevajBazo(req, res, next) {
  if (!bazaPovezana()) {
    // Na lastnem računalniku (razvoj) pokaži tudi razlog, da je jasno, kaj popraviti.
    const razlog = process.env.NODE_ENV === "production" ? "" : razlogBrezBaze();
    const message = "Prijava trenutno ni na voljo" + (razlog ? `: ${razlog}` : ".");
    return res.status(503).json({ message });
  }
  next();
}

// Samo za admine (ADMIN_EMAIL). Drugim pove, da pot ne obstaja, da se ne ve, da admin stran je.
export function zahtevajAdmina(req, res, next) {
  if (!req.uporabnik) return res.status(401).json({ message: "Za to se moraš prijaviti." });
  if (!jeAdmin(req.uporabnik)) return res.status(404).json({ message: "API pot ne obstaja." });
  next();
}
