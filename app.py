from flask import Flask, request, jsonify, send_file

app = Flask(__name__)

@app.route("/")
def home():
    return send_file("index.html")

@app.route("/health")
def health():
    return "OK", 200

# @app.route("/events")
# def events():
#     city = request.args.get("city")

#     # Fake data (replace later with APIs)
#     data = [
#         {
#             "name": "Music Festival",
#             "date": "2026-05-01",
#             "location": city,
#             "image": "https://via.placeholder.com/150"
#         },
#         {
#             "name": "Food Expo",
#             "date": "2026-05-03",
#             "location": city,
#             "image": "https://via.placeholder.com/150"
#         }
#     ]

#     return jsonify(data)

app.get("/events", async (req, res) => {
  const city = req.query.city || "Richmond";

  try {
    const response = await axios.get(
      `https://app.ticketmaster.com/discovery/v2/events.json`,
      {
        params: {
          apikey: API_KEY,
          city: city
        }
      }
    );

    const rawEvents = response.data._embedded?.events || [];

    const events = rawEvents.map(event => ({
      name: event.name,
      date: event.dates.start.localDate,
      location: event._embedded?.venues?.[0]?.name,
      lat: event._embedded?.venues?.[0]?.location?.latitude,
      lng: event._embedded?.venues?.[0]?.location?.longitude
    }));

    res.json(events);
  } catch (error) {
    console.error(error.message);
    res.status(500).send("Error fetching events");
  }
});

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080)
