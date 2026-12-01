// api/models/admin-dnevnik.js
// Kdo od adminov je kdaj kaj spremenil pri katerem uporabniku (blokiranje, urejanje, izbris …).
import mongoose from "mongoose";

const adminDnevnikSchema = new mongoose.Schema(
  {
    admin: { type: String, required: true }, // e-naslov admina
    akcija: { type: String, required: true }, // uredi, blokiraj, odblokiraj, odjavi, izbrisi
    uporabnik: { type: mongoose.Schema.Types.ObjectId, ref: "Uporabnik" },
    email: String, // e-naslov uporabnika (ostane tudi po izbrisu računa)
    podrobnosti: String,
  },
  { timestamps: { createdAt: "cas", updatedAt: false } }
);

adminDnevnikSchema.index({ cas: -1 });

export default mongoose.model("AdminDnevnik", adminDnevnikSchema, "admin_dnevnik");
