const express = require("express");
const axios = require("axios");
const cors = require("cors");

const app = express();
app.use(cors()); // IMPORTANT for frontend

const API_KEY = "	Yq6GB1kgbOhbO4HkzAan3ruu3HAgIpxR";

app.get("/health", (req, res) => {
  res.send("OK");
});

app.get("/events", async (req, res) => {
  const city = req.query.city || "Richmond";

  try {
    const response = await axios.get(
      "https://app.ticketmaster.com/discovery/v2/events.json",
      {
        params: {
          apikey: API_KEY,
          city: city,
          size: 20
        }
      }
    );

    const events = response.data._embedded?.events || [];

    res.json(events);
  } catch (error) {
    console.error(error.message);
    res.status(500).send("Error fetching events");
  }
});

const PORT = process.env.PORT || 3000;

app.listen(PORT, '0.0.0.0', () => {
  console.log(`Server running on port ${PORT}`);
});