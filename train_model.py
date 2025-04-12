import pandas as pd
from sklearn.linear_model import LinearRegression
import pickle

data = {
    'Minutes': [10, 20, 30, 40, 50, 60, 70, 80, 90],
    'Calories': [70, 140, 210, 280, 350, 420, 490, 560, 630]
}

df = pd.DataFrame(data)
X = df[['Minutes']]
y = df['Calories']

model = LinearRegression()
model.fit(X, y)

with open('model.pkl', 'wb') as f:
    pickle.dump(model, f)

print("Model trained and saved!")