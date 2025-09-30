from flask import Flask, jsonify
import markovify
import json
import re
print("Loading pre-trained model into memory...")
with open("chord_model.json") as f:
    model_json = json.load(f)
    text_model = markovify.Text.from_json(model_json)
print("Model loaded successfully.")
app = Flask(__name__)

@app.route("/", methods=['GET'])
def index():
    return jsonify({
        "message": "Welcome to the Muse Generator ML API.",
        "endpoints": ["/generate"]
    })
@app.route("/generate", methods=['GET'])
def generate_prompt():
    for _ in range(10):
        progression = text_model.make_short_sentence(max_chars=40, min_chars=8)
        if progression:
            clean_progression = re.sub(r'<[^>]+>', '', progression).strip()
            response = {
                "key": "Generated",
                "progression":clean_progression,
                "tempoBPM": 120
            }
            return jsonify(response)
    return jsonify({"error": "Could not generate a valid progression after multiple attempts"}), 500