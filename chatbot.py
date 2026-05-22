from flask import Flask, request, jsonify

app = Flask(__name__)

# Simple project idea database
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

def detect_interest(text):
    text = text.lower()
    if "python" in text:
        return "python"
    if "web" in text or "html" in text:
        return "web"
    if "ai" in text or "machine learning" in text:
        return "ai"
    return None

@app.route("/chat", methods=["POST"])
def chat():
    user_input = request.json.get("message", "")
    interest = detect_interest(user_input)

    if interest:
        return jsonify({
            "response": f"Great choice. Here are some {interest} project ideas:",
            "ideas": PROJECTS[interest]
        })

    return jsonify({"response": "Tell me what area you're interested in: Python, Web, or AI."})

if __name__ == "__main__":
    app.run(debug=True)
