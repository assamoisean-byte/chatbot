# app.py → Flask backend

from flask import Flask, request, jsonify, render_template

import pickle
import os

app = Flask(__name__)

current_directory = os.getcwd()
print("Current Working Directory:", current_directory)

# Load trained model + vectorizer
with open("chatbot_model.pkl", "rb") as f:
    vectorizer, model = pickle.load(f)

# Project idea database
PROJECTS = {
    "python": [
        "Build a password generator",
        "Create a weather app using an API",
        "Make a text-based adventure game"
    ],
    "web": [
        "Personal portfolio website",
        "Simple blog with HTML/CSS/JS",
        "To‑do list app with localStorage"
    ],
    "ai": [
        "Sentiment analyzer using Python",
        "Spam classifier with scikit‑learn",
        "Basic chatbot with rule-based NLP"
    ]
}

def predict_intent(text):
    X = vectorizer.transform([text])
    prediction = model.predict(X)[0]
    return prediction
@app.route("/")
def home():
    return render_template("index.html")

@app.route("/chat", methods=["POST"])
def chat():
    user_input = request.json.get("message", "")

    intent = predict_intent(user_input)

    if intent in PROJECTS:
        return jsonify({
            "response": f"Here are some {intent} project ideas:",
            "ideas": PROJECTS[intent]
        })

    return jsonify({"response": "I'm not sure yet — try asking about Python, Web, or AI projects."})

if __name__ == "__main__":
    app.run(debug=True)
