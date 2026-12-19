import pandas as pd
import joblib

model = joblib.load("model.pkl")

df = pd.read_csv("predict.csv")

X = df[["area_sqft", "bedrooms", "bathrooms"]]

predictions = model.predict(X)

df["predicted_price"] = predictions.round(2)

print("\n===== HOUSE PRICE PREDICTION =====\n")

print(df.to_string(index=False))

print("\nPrediction completed successfully!")
