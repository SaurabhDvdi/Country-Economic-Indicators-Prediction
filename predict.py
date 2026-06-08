import joblib
import pandas as pd
from scipy.sparse import hstack

model = joblib.load("models/exports_fertility_gdpp_model.pkl")
encoder = joblib.load("models/country_encoder.pkl")

country = input("Country: ")
year = int(input("Edition/Year: "))

country_encoded = encoder.transform([[country]])
year_df = pd.DataFrame({"Edition":[year]})

X = hstack([country_encoded, year_df])

prediction = model.predict(X)

print("\nPredictions:")
print("Exports:", prediction[0][0])
print("Fertility:", prediction[0][1])
print("GDPP:", prediction[0][2])