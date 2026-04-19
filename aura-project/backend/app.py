from flask import Flask, request, jsonify
from flask_cors import CORS
import random

app = Flask(__name__)
CORS(app)

@app.route("/predict", methods=["POST"])
def predict():
    if 'file' not in request.files:
        return jsonify({"error": "No file uploaded"})
    
    file = request.files['file']
    
    # Random result for demo
    result = random.choice(["Real", "Fake"])
    confidence = str(random.randint(70, 95)) + "%"

    return jsonify({
        "result": result,
        "confidence": confidence
    })
if __name__ == "__main__":
    app.run(debug=True)