const express = require("express");
const axios = require("axios");
const path = require("path");

const app = express();
const PORT = process.env.PORT || 3000;
const BACKEND_URL = process.env.BACKEND_URL || "http://flask-backend-service:5000";

app.use(express.json());
app.use(express.urlencoded({ extended: true }));
app.use(express.static(path.join(__dirname, "public")));

app.get("/health", (req, res) => {
  res.status(200).json({
    status: "healthy",
    service: "express-frontend",
    backend_url: BACKEND_URL,
    pod: process.env.HOSTNAME || "local"
  });
});

app.get("/api/submissions", async (req, res) => {
  try {
    const response = await axios.get(`${BACKEND_URL}/api/submissions`, { timeout: 5000 });
    res.status(200).json(response.data);
  } catch (err) {
    res.status(502).json({
      status: "error",
      message: "Failed to reach Flask backend service",
      details: err.message
    });
  }
});

app.post("/submit", async (req, res) => {
  try {
    const response = await axios.post(`${BACKEND_URL}/api/submit`, req.body, { timeout: 5000 });
    res.status(response.status).json(response.data);
  } catch (err) {
    const status = err.response ? err.response.status : 502;
    const data = err.response ? err.response.data : {
      status: "error",
      message: "Error communicating with Flask backend: " + err.message
    };
    res.status(status).json(data);
  }
});

app.listen(PORT, "0.0.0.0", () => {
  console.log(`Express Frontend listening on port ${PORT}`);
  console.log(`Configured BACKEND_URL: ${BACKEND_URL}`);
});
