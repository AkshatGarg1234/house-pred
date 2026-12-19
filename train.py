import pandas as pd
from sklearn.linear_model import LinearRegression
import joblib

df = pd.read_csv("train.csv")

X = df[["area_sqft", "bedrooms", "bathrooms"]]
y = df["price"]

model = LinearRegression()
model.fit(X, y)

joblib.dump(model, "model.pkl")

print("Model trained successfully")
print("Model saved as model.pkl")
