import pickle
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.naive_bayes import MultinomialNB

# Training data (you can expand this anytime)
TRAINING_DATA = [
    ("I want python project ideas", "python"),
    ("Give me something to build in python", "python"),
    ("Any scripting projects", "python"),
    ("I want to learn web development", "web"),
    ("Give me HTML CSS project ideas", "web"),
    ("I want to build a website", "web"),
    ("I want AI project ideas", "ai"),
    ("Machine learning projects please", "ai"),
    ("I want to build something with artificial intelligence", "ai"),
]

texts = [text for text, label in TRAINING_DATA]
labels = [label for text, label in TRAINING_DATA]

# Convert text → numerical features
vectorizer = CountVectorizer()
X = vectorizer.fit_transform(texts)

# Train classifier
model = MultinomialNB()
model.fit(X, labels)

# Save model + vectorizer
with open("chatbot_model.pkl", "wb") as f:
    pickle.dump((vectorizer, model), f)

print("Model trained and saved as chatbot_model.pkl")
