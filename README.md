# Predicción de Churn - API en producción

Demo en vivo: https://churn-app-k12m.onrender.com/
Repo: github.com/Probep/churn---app

Modelo de Machine Learning que predice abandono de clientes.

## Qué hace
- Entrena un modelo de ML con datos reales en PostgreSQL
- Expone la predicción por API REST con FastAPI: POST /predict
- Guarda cada predicción en base de datos para historial
- Desplegado en Render con frontend que lo consume

## Stack
Python, FastAPI, PostgreSQL (Neon), Render, Pandas, Scikit-learn

## Cómo correrlo
pip install -r requirements.txt
uvicorn main:app --reload

## Autor
Cristóbal Lara Figueroa - Cuernavaca, Morelos
objetivar2@gmail.com
