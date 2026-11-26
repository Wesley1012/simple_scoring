import joblib
from fastapi import FastAPI
from ..model.client import ClientData


app = FastAPI()
model = joblib.load("./data/model.pkl")

@app.post("/score")
def score(data: ClientData):
    features = [data.age, data.income, data.education, data.work, data.car]
    approved = not model.predict([features])[0].item()      # approved = (data.income > 50 and data.work) or (not data.car and data.work)
    return {"approved": approved}
