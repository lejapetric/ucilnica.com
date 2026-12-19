// api/models/uporabnik.js
import mongoose from "mongoose";
import bcrypt from "bcryptjs";
import { PAKETI } from "../utils/dostop.js";

// Tipi šol: srednja strokovna šola → poklicna matura, gimnazija → splošna matura,
// neznano = uporabnik vrste šole (še) ni izbral (privzeto ob registraciji).
export const TIPI_SOL = ["neznano", "gimnazija", "srednja_strokovna"];
export const RAVNI = ["osnovna", "visja"];

const uporabnikSchema = new mongoose.Schema(
  {
    // Uporabniško ime (prikaz na strani); edinstvenost ne glede na velike/male črke
    // zagotavlja uporabniskoImeKljuc (nastavi se samodejno).
    uporabniskoIme: { type: String, trim: true, maxlength: 30 },
    uporabniskoImeKljuc: { type: String, index: { unique: true, sparse: true } },
    // Ime, priimek in starost se ob registraciji ne vpisujejo več (ostanejo pri starejših računih).
    ime: { type: String, trim: true, maxlength: 100, default: "" },
    priimek: { type: String, trim: true, maxlength: 100, default: "" },
    starost: { type: Number, min: 10, max: 120 },
    email: { type: String, required: true, unique: true, lowercase: true, trim: true, maxlength: 254 },
    gesloHash: { type: String, required: true, select: false },
    // false = registriran, a e-naslova še ni potrdil. Računi, ustvarjeni pred potrjevanjem
    // e-pošte, polja nimajo in veljajo za potrjene.
    emailPotrjen: Boolean,
    // sha256 žetona iz povezave v e-pošti (sam žeton gre samo v e-pošto)
    potrditevHash: { type: String, select: false, index: { sparse: true } },
    potrditevVelja: { type: Date, select: false },
    // Pozabljeno geslo: sha256 enkratnega žetona iz e-pošte in do kdaj velja (1 ura)
    ponastavitevHash: { type: String, select: false, index: { sparse: true } },
    ponastavitevVelja: { type: Date, select: false },
    // Poveča se ob spremembi gesla: vse prej izdane prijave (piškotki) prenehajo veljati
    sejaVerzija: { type: Number, default: 0 },
    // Blokiran račun se ne more prijaviti (nastavi admin); ob blokiranju se odjavi z vseh naprav
    blokiran: { type: Boolean, default: false },
    blokiranRazlog: { type: String, trim: true, maxlength: 300 },
    blokiranOb: Date,
    // Zadnji obisk strani (na ~10 minut natančno), za število aktivnih uporabnikov na admin strani
    zadnjiObisk: { type: Date, index: true },
    // Skupni aktivni čas na strani v sekundah (od začetka merjenja), za admin stran
    casNaStrani: { type: Number, default: 0 },

    // Profil
    slika: { type: String, maxlength: 120_000 }, // data:image/jpeg;base64,… (pomanjšana v brskalniku)
    tipSole: { type: String, enum: TIPI_SOL, default: "neznano" },
    letnik: { type: Number, min: 1, max: 4 },
    letoMature: { type: Number, min: 2000, max: 2100 },
    ravenMatematike: { type: String, enum: RAVNI },
    sola: { type: String, trim: true, maxlength: 120, default: "" },
    // Predmeti, ki jih uporabnik opravlja na maturi (imena map v public/views, npr.
    // "matematika" ali "poklicna_matematika"); pokažejo se na vrhu naslovnice.
    predmeti: { type: [String], default: undefined },

    // Nastavitve
    nastavitve: {
      novice: { type: Boolean, default: false },
      opomniki: { type: Boolean, default: true },
    },

    paket: { type: String, enum: PAKETI, default: "brezplacno" },
    // Do kdaj velja plačan paket (nastavi plačilni sistem); prazno = brez omejitve
    paketVelja: Date,
    // Stripe: id kupca in že obdelana enkratna plačila (da se ponovljen webhook ne šteje dvakrat)
    stripeKupec: { type: String, index: { unique: true, sparse: true } },
    obdelanaPlacila: { type: [String], select: false },
    // Podatki za račun, ki jih kupec vpiše pred plačilom (plačnik je lahko tudi starš ali šola)
    podatkiZaRacun: {
      type: new mongoose.Schema(
        {
          ime: String, email: String, ulica: String, posta: String, kraj: String, drzava: String,
          podjetje: String, davcna: String,
          // Kdaj je kupec sprejel pogoje in se odpovedal 14-dnevnemu odstopu (ZVPot-1)
          soglasjeOb: Date,
        },
        { _id: false }
      ),
      select: false,
    },
    // Zgodovina plačil (iz Stripe webhooka), za račune in admin stran
    placila: {
      type: [
        new mongoose.Schema(
          {
            stripeId: String, datum: Date, znesek: Number, valuta: String,
            paket: String, obdobje: String, racun: String,
          },
          { _id: false }
        ),
      ],
      default: undefined,
      select: false,
    },
  },
  {
    timestamps: true,
    toJSON: {
      transform: (doc, ret) => {
        delete ret.gesloHash;
        delete ret.potrditevHash;
        delete ret.potrditevVelja;
        delete ret.ponastavitevHash;
        delete ret.ponastavitevVelja;
        delete ret.obdelanaPlacila;
        delete ret.stripeKupec;
        delete ret.podatkiZaRacun;
        delete ret.placila;
        delete ret.sejaVerzija;
        delete ret.blokiranRazlog;
        delete ret.blokiranOb;
        delete ret.zadnjiObisk;
        delete ret.casNaStrani;
        delete ret.__v;
        delete ret.uporabniskoImeKljuc;
        return ret;
      },
    },
  }
);

// ključ za edinstvenost (male črke) sledi uporabniškemu imenu
uporabnikSchema.path("uporabniskoIme").set(function (v) {
  const ime = typeof v === "string" ? v.trim() : v;
  this.uporabniskoImeKljuc = ime ? ime.toLowerCase() : undefined;
  return ime;
});

uporabnikSchema.methods.nastaviGeslo = async function (geslo) {
  this.gesloHash = await bcrypt.hash(geslo, 12);
};

uporabnikSchema.methods.preveriGeslo = function (geslo) {
  return bcrypt.compare(geslo, this.gesloHash);
};

export default mongoose.model("Uporabnik", uporabnikSchema, "uporabniki");
