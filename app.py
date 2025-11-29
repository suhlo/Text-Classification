from flask import Flask, request, jsonify, render_template
from langdetect import detect, DetectorFactory, LangDetectException
import joblib
import os

# Make langdetect deterministic
DetectorFactory.seed = 0

app = Flask(__name__)

# Paths
MODEL_DIR = "models"
MODEL_PATH = os.path.join(MODEL_DIR, "text_classification_model.pkl")

# Ensure model exists
if not os.path.exists(MODEL_PATH):
    raise FileNotFoundError(
        f"{MODEL_PATH} not found. "
        "Run 'python train_model.py' first to train and save the model."
    )

# Load the sklearn Pipeline (TF-IDF + classifier)
model = joblib.load(MODEL_PATH)


@app.route("/", methods=["GET"])
def index():
    """
    Render the main page.
    """
    return render_template("index.html")


@app.route("/predict", methods=["POST"])
def predict():
    """
    API endpoint for prediction.

    Expects JSON:
        { "text": "some string" }

    Returns JSON:
        {
          "predicted_label": "...",          # raw model label
          "corrected_label": "...",          # after combining with langdetect
          "detected_language_code": "kn",    # from langdetect
          "used_langdetect_override": true/false,
          "error": null
        }
    """
    data = request.get_json(silent=True)

    if not data or "text" not in data:
        return jsonify({"error": "No text provided"}), 400

    text = str(data["text"]).strip()
    if not text:
        return jsonify({"error": "Empty text"}), 400

    # 1) Model prediction (from your trained classifier)
    try:
        model_label = model.predict([text])[0]
    except Exception as e:
        return jsonify({"error": f"Model prediction failed: {e}"}), 500

    # 2) langdetect prediction (language code)
    detected_code = None
    try:
        detected_code = detect(text)  # e.g., "kn", "te", "ta"
    except LangDetectException:
        detected_code = None

    # 3) Map langdetect code -> your dataset labels
    code_to_label = {
        "kn": "Kannada",
        "te": "Telugu",
        "ta": "Tamil",
        "en": "English",
        "hi": "Hindi",
        # add more if needed, matching your CSV labels
    }

    corrected_label = model_label
    used_override = False

    if detected_code in code_to_label:
        ld_label = code_to_label[detected_code]

        # If langdetect strongly disagrees with model, override.
        # This is especially useful for Kannada vs Telugu confusion.
        if ld_label != model_label:
            corrected_label = ld_label
            used_override = True

    return jsonify(
        {
            "predicted_label": model_label,
            "corrected_label": corrected_label,
            "detected_language_code": detected_code,
            "used_langdetect_override": used_override,
            "error": None,
        }
    )


if __name__ == "__main__":
    # Development server
    app.run(host="0.0.0.0", port=5000, debug=True)
