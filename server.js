// server.js
import "dotenv/config";
import app from "./app.js";
import { poveziBazo } from "./api/db.js";
import { zacniBelezenjeObiskov } from "./api/utils/obiski.js";
import { indeks } from "./api/utils/iskanje.js";

const port = process.env.PORT || 3000;

await poveziBazo();
zacniBelezenjeObiskov();

// Iskalni indeks zgradi takoj ob zagonu, ne šele ob prvem iskanju.
indeks().then(
  (strani) => console.log(`Iskalni indeks: ${strani.length} strani`),
  (err) => console.error("Iskalni indeks se ni zgradil:", err),
);

app.listen(port, () => {
  console.log(
    `Učilnica.com started in ${process.env.NODE_ENV || "development"} listening on port ${port}!`
  );
});
