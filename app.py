from flask import Flask, render_template, request
import pickle

app = Flask(__name__)

model = pickle.load(open('model.pkl', 'rb'))

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    minutes = float(request.form['minutes'])
    prediction = model.predict([[minutes]])[0]
    return render_template('index.html', prediction_text=f"Estimated Calories Burned: {prediction:.2f} kcal")

if __name__ == '__main__':
    app.run(debug=True)