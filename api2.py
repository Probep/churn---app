from fastapi.responses import FileResponse
import json
import math

from fastapi import FastAPI

app = FastAPI()
from fastapi.middleware.cors import CORSMiddleware

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)
with open("model.json") as f:
    modelo = json.load(f)

w1 = modelo["w1"]
w2 = modelo["w2"]
b = modelo["b"]

def sigmoid(z):
    return 1 / (1 + math.exp(-z))

@app.get("/predict")
def predict(meses: float, gasto: float):
    x1 = meses / 24.0
    x2 = gasto / 100.0
    z = w1 * x1 + w2 * x2 + b
    prob = sigmoid(z)
    return {
        "meses": meses,
        "gasto": gasto,
        "probabilidad_churn": round(prob, 4),
        "prediccion": "SE VA" if prob > 0.5 else "SE QUEDA"
    }

@app.get("/")
def home():
    return FileResponse("index.html")
    