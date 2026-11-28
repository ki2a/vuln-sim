const express = require("express");
const { exec } = require("child_process");
const app = express();

app.get("/search", (req, res) => {
  // Reflected XSS
  res.send("<p>Results for " + req.query.q + "</p>");
});

app.get("/run", (req, res) => {
  // Command injection
  exec("ls " + req.query.dir, (err, out) => res.send(out));
});

app.get("/calc", (req, res) => {
  // Code injection
  res.send(String(eval(req.query.expr)));
});

app.get("/go", (req, res) => {
  // Open redirect
  res.redirect(req.query.url);
});

app.get("/dom", (req, res) => {
  // DOM XSS sink in served script
  res.send("<script>document.write(location.hash.slice(1))</script>");
});

// Hardcoded JWT secret
const JWT_SECRET = "changeme-super-secret";

app.listen(3000);
