# Import necessary libraries
import numpy as np
import joblib                                      # load the serialized pipeline
import pandas as pd                                # data manipulation
from flask import Flask, request, jsonify          # Flask API primitives

# Initialise the Flask app
learn_api = Flask("ExtraLearn")

# Load the tuned Random Forest pipeline once at start-up (not per request).
# The pipeline bundles the fitted OneHotEncoder with the Random Forest classifier,
# so the API receives raw features and handles encoding internally.
model = joblib.load("learn_model.joblib")


@learn_api.get("/")
def home():
    """Health-check route confirming the API is live."""
    return "Welcome to the Lead Prediction System"


@learn_api.post("/v1/predict")
def predict_lead():
    """
    Accept a single lead record as JSON and return the predicted conversion flag.

    Expected payload keys:
        age, current_occupation, first_interaction, profile_completed,
        website_visits, time_spent_on_website, page_views_per_visit,
        last_activity, print_media_type1, print_media_type2,
        digital_media, educational_channels, referral
    """
    data = request.get_json()

    # Build a single-row DataFrame with the exact columns the pipeline expects
    sample = {
        "age": data["age"],
        "current_occupation": data["current_occupation"],
        "first_interaction": data["first_interaction"],
        "profile_completed": data["profile_completed"],
        "website_visits": data["website_visits"],
        "time_spent_on_website": data["time_spent_on_website"],
        "page_views_per_visit": data["page_views_per_visit"],
        "last_activity": data["last_activity"],
        "print_media_type1": data["print_media_type1"],
        "print_media_type2": data["print_media_type2"],
        "digital_media": data["digital_media"],
        "educational_channels": data["educational_channels"],
        "referral": data["referral"],
    }
    input_data = pd.DataFrame([sample])

    # Predict and unwrap to a Python scalar for JSON serialisation
    prediction = model.predict(input_data).tolist()[0]

    return jsonify({"Lead": prediction})


if __name__ == "__main__":
    # Debug server for local testing; production uses Gunicorn (see Dockerfile)
    learn_api.run(debug=True)
