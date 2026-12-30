from fastapi.responses import FileResponse
import json
import math
import os
from fastapi import FastAPI
import psycopg2
from psycopg2.extras import RealDictCursor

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

DATABASE_URL = os.environ.get("DATABASE_URL")

def get_conn():
    return psycopg2.connect(DATABASE_URL, cursor_factory=RealDictCursor)

try:
    conn = get_conn()
    cur = conn.cursor()
    cur.execute("""
        CREATE TABLE IF NOT EXISTS historial (
            id SERIAL PRIMARY KEY,
            meses FLOAT,
            gasto FLOAT,
            pct FLOAT,
            pred TEXT,
            creado TIMESTAMP DEFAULT NOW()
        )
    """)
    conn.commit()
    conn.close()
except Exception as e:
    print("Error creando tabla:", e)

def sigmoid(z):
    return 1 / (1 + math.exp(-z))

@app.get("/predict")
def predict(meses: float, gasto: float):
    x1 = meses / 24.0
    x2 = gasto / 100.0
    z = w1 * x1 + w2 * x2 + b
    prob = sigmoid(z)
    pred = "SE VA" if prob > 0.5 else "SE QUEDA"
    pct = round(prob * 100, 1)

    try:
        conn = get_conn()
        cur = conn.cursor()
        cur.execute("INSERT INTO historial (meses, gasto, pct, pred) VALUES (%s,%s,%s,%s)", (meses, gasto, pct, pred))
        conn.commit()
        conn.close()
    except Exception as e:
        print("Error guardando:", e)

    return {
        "meses": meses,
        "gasto": gasto,
        "probabilidad_churn": round(prob, 4),
        "prediccion": pred
    }

@app.get("/historial")
def historial():
    try:
        conn = get_conn()
        cur = conn.cursor()
        cur.execute("SELECT meses, gasto, pct, pred FROM historial ORDER BY id DESC LIMIT 20")
        rows = cur.fetchall()
        conn.close()
        return rows
    except Exception as e:
        print(e)
        return []

@app.get("/")
def home():
    return FileResponse("index.html")
