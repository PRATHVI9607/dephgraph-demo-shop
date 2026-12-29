const express = require("express");
const axios = require("axios");
const _ = require("lodash");

const API = process.env.API_URL || "http://localhost:5000";
const app = express();

app.get("/", async (req, res) => {
  try {
    const { data } = await axios.get(API + "/products");
    const items = data.map((p) => "<li>" + _.escape(p.name) + ": " + Number(p.price).toFixed(2) + "</li>").join("");
    res.send("<h1>Demo shop</h1><ul>" + items + "</ul>");
  } catch (err) {
    res.status(502).send("Product API unavailable");
  }
});

app.listen(3000);
