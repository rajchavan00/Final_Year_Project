# app.py

from flask import Flask, request, jsonify
from utils.scraper import fetch_social_media_data
from utils.preprocess import prepare_features
from utils.model_loader import load_model
from utils.db import init_db, save_request
from flask import render_template

import numpy as np

app = Flask(__name__)

# Initialize DB connection
init_db(app)

# Load ML model
model = load_model()


@app.route("/", methods=["GET"])
def home():
    return jsonify({"message": "Fake Account Detection Backend running"}), 200


@app.route("/predict", methods=["POST"])
def predict():
    """
    Accepts JSON:
      { "profile_url": "https://www.instagram.com/username/" }
    OR
      { "username": "username" }

    Returns prediction JSON with scraped features.
    """

    data = request.get_json(force=True, silent=True)

    if not data:
        return jsonify({"error": "Invalid JSON body"}), 400

    input_value = (
        data.get("profile_url")
        or data.get("username")
        or data.get("url")
    )

    if not input_value:
        return jsonify({"error": "Profile URL or username required"}), 400

    # ---------------- SCRAPING ----------------
    scraped = fetch_social_media_data(input_value)

    if scraped is None:
        return jsonify({"error": "Failed to fetch account data"}), 500

    if "error" in scraped:
        return jsonify({
            "error": scraped["error"],
            "suggestion": "Instagram may be blocking or rate limiting. Try again later."
        }), 400

    # ---------------- FEATURE PREPARATION ----------------
    try:
        features = prepare_features(scraped)
        features_array = np.array(features).reshape(1, -1)

        print("Prepared Features:", features)
        print("Feature Length:", len(features))

    except Exception as e:
        return jsonify({"error": f"Feature preparation failed: {str(e)}"}), 500

    # ---------------- PREDICTION ----------------
    try:
        pred = model.predict(features_array)[0]

        prob = None
        if hasattr(model, "predict_proba"):
            prob = float(model.predict_proba(features_array).max())

    except Exception as e:
        return jsonify({"error": f"Model prediction failed: {str(e)}"}), 500

    label_map = {
        0: "Real Account",
        1: "Fake Account"
    }

    label_text = label_map.get(int(pred), str(pred))

    response = {
        "username": scraped.get("username"),
        "prediction": label_text,
        "probability": prob,
        "scraped_data": scraped
    }

    # ---------------- DATABASE SAVE ----------------
    try:
        save_request(response)
    except Exception as e:
        response["db_error"] = str(e)

    return jsonify(response), 200

@app.route("/app")
def frontend():
    return render_template("index.html")


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5001, debug=True)