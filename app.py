import os
from flask import Flask, request, jsonify
from flask_cors import CORS
from places import get_top_50_attractions

app = Flask(__name__)
CORS(app)

# Read SerpAPI key (for local dev you can hardcode if you want)
SERPAPI_KEY = os.environ.get("SERPAPI_KEY", "764f6562ac7a13291ac92c6a7759fe148a5063770000a6e20e36a6c4edee6368")

@app.route("/api/places")
def places():
    city = request.args.get("city")
    tag = request.args.get("tag", "tourist attractions")

    if not city:
        return jsonify({"error": "City is required"}), 400

    try:
        places_list = get_top_50_attractions(city, SERPAPI_KEY, tag)
        return jsonify({"places": places_list})
    except Exception as e:
        return jsonify({"error": str(e)}), 500


if __name__ == "__main__":
    app.run(debug=True, port=5000)
