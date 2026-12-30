from fastapi.responses import FileResponse
import json
import math
import os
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

ARCHIVO_HISTORIAL = "historial.json"

def sigmoid(z):
    return 1 / (1 + math.exp(-z))

def cargar_historial():
    if not os.path.exists(ARCHIVO_HISTORIAL):
        return []
    try:
        with open(ARCHIVO_HISTORIAL) as f:
            return json.load(f)
    except:
        return []

def guardar_historial(item):
    h = cargar_historial()
    h.insert(0, item)
    h = h[:20]  # solo últimas 20
    with open(ARCHIVO_HISTORIAL, "w") as f:
        json.dump(h, f)

@app.get("/predict")
def predict(meses: float, gasto: float):
    x1 = meses / 24.0
    x2 = gasto / 100.0
    z = w1 * x1 + w2 * x2 + b
    prob = sigmoid(z)
    pred = "SE VA" if prob > 0.5 else "SE QUEDA"
    pct = round(prob * 100, 1)

    # Guardar en servidor
    guardar_historial({
        "meses": meses,
        "gasto": gasto,
        "pct": pct,
        "pred": pred
    })

    return {
        "meses": meses,
        "gasto": gasto,
        "probabilidad_churn": round(prob, 4),
        "prediccion": pred
    }

@app.get("/historial")
def historial():
    return cargar_historial()

@app.get("/")
def home():
    return FileResponse("index.html")
