from flask import Flask, request, jsonify
import pickle

app = Flask(__name__)

model = pickle.load(open('model.pkl', 'rb'))
vectorizer = pickle.load(open('vectorizer.pkl', 'rb'))

def get_sources():
    return [
        "https://www.altnews.in/",
        "https://www.snopes.com/",
        "https://factcheck.org/"
    ]

@app.route('/predict', methods=['POST'])
def predict():
    data = request.json
    text = data['text']

    vec = vectorizer.transform([text])
    prob = model.predict_proba(vec)[0]

    label = "Real" if prob[1] > 0.5 else "Fake"
    confidence = float(max(prob))

    return jsonify({
        "prediction": label,
        "confidence": confidence,
        "sources": get_sources(),
        "explanation": "Prediction based on trained ML model (TF-IDF + Logistic Regression)"
    })

if __name__ == '__main__':
    app.run(debug=True)
