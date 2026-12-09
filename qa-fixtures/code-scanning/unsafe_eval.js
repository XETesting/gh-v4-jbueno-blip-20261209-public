// QA fixture: intentionally vulnerable so code scanning has an alert to report.
// Never run or deploy this file. It is not part of the Meridian web app.
const express = require("express");

const app = express();

app.get("/qa/calc", (req, res) => {
  res.send(String(eval(req.query.expr)));
});

module.exports = app;
