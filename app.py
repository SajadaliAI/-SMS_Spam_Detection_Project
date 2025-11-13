from flask import Flask, request, render_template
import pickle

# Flask app banate hain
app = Flask(__name__)

# Model aur vectorizer load karte hain
model = pickle.load(open("spam_model.pkl", "rb"))
vectorizer = pickle.load(open("vectorizer.pkl", "rb"))

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/predict", methods=["POST"])
def predict():
    if request.method == "POST":
        # User ka SMS
        message = request.form["message"]

        # Transform text to numbers
        data = [message]
        vect = vectorizer.transform(data)

        # Prediction
        result = model.predict(vect)[0]

        output = "Spam 🚫" if result == 1 else "Not Spam ✅"

        return render_template("index.html", prediction_text=f"Message: {output}")

if __name__ == "__main__":
    app.run(debug=True)
