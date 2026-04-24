from fastapi import FastAPI
import joblib
import numpy as np
from pydantic import BaseModel

app = FastAPI()
try:
    model = joblib.load("model.joblib")
except FileNotFoundError:
    raise RuntimeError("model.joblib not found. Run train.py first.")


class IrisFeatures(BaseModel):
    sepal_length: float
    sepal_width: float
    petal_length: float
    petal_width: float

@app.get("/")
def read_root():

    return {"message": "ML API is running"}

@app.post("/predict")
def predict(data: IrisFeatures):

    features = np.array([[data.sepal_length, data.sepal_width, 
                          data.petal_length, data.petal_width]])
    prediction = model.predict(features)
    return {"prediction": int(prediction[0])} 