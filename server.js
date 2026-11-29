// server.js
import "dotenv/config";
import express from "express";
import app from "./app.js";
import kmalu from "./api/middleware/kmalu.js";
import { poveziBazo } from "./api/db.js";

const port = process.env.PORT || 3000;

await poveziBazo();

// Production: zaenkrat samo naslovnica, ostalo »Kmalu na voljo« (api/middleware/kmalu.js)
const streznik = express();
streznik.disable("x-powered-by");
streznik.use(kmalu);
streznik.use(app);

streznik.listen(port, () => {
  console.log(
    `Učilnica.com started in ${process.env.NODE_ENV || "development"} listening on port ${port}!`
  );
});
