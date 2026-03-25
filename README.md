# 🧠 NLP Customer Experience Analyzer & SQL Data Pipeline

![Python](https://img.shields.io/badge/Python-3.9+-blue.svg)
![NLP](https://img.shields.io/badge/NLP-VADER%20Sentiment-orange.svg)
![ETL](https://img.shields.io/badge/Data%20Engineering-ETL%20Pipeline-green.svg)
![SQLite](https://img.shields.io/badge/Database-SQLite3-lightgrey.svg)
![Pandas](https://img.shields.io/badge/Data-Pandas-150458.svg)

## 📌 Visión General
Este proyecto es una arquitectura de datos (Data Pipeline) diseñada para el departamento de **Customer Experience (CX)**. Automatiza el procesamiento masivo de reseñas de clientes utilizando **Inteligencia Artificial (Procesamiento de Lenguaje Natural)** para clasificar el sentimiento y despliega los resultados en una base de datos relacional para su análisis inmediato.

El objetivo de negocio es reducir el tiempo de lectura manual de feedback de horas a milisegundos, identificando instantáneamente a los "clientes en riesgo" para atención prioritaria.

## 🚀 Características Principales

* **🤖 Análisis de Sentimiento (NLP):** Implementación del modelo matemático VADER para analizar la polaridad del texto y asignar una calificación (Positivo, Neutral, Negativo).
* **🌍 Pipeline de Traducción al Vuelo:** Integración de la API de Google Translator (`deep-translator`) para traducir comentarios del español al inglés en tiempo real, eliminando el sesgo del idioma en el modelo NLP original.
* **🛢️ Arquitectura ETL Automatizada:** * **Extract:** Lectura de datos crudos desde archivos de Excel.
  * **Transform:** Limpieza de texto, traducción y asignación de *score* matemático.
  * **Load:** Inyección automática de los datos procesados en un motor de base de datos **SQLite**.
* **🚨 Alertas de Negocio con SQL:** Consultas estructuradas automatizadas (`pd.read_sql_query`) para filtrar e imprimir un reporte exclusivo de clientes detractores que requieren soporte técnico urgente.

## 🛠️ Stack Tecnológico

* **Lenguaje Core:** Python
* **Ingeniería de Datos (ETL):** Pandas, SQLite3
* **Inteligencia Artificial:** `vaderSentiment`
* **Integración de APIs:** `deep-translator`
* **Input/Output:** Archivos `.xlsx` (OpenPyXL) y bases de datos `.db`

## 🧠 Flujo de Trabajo del Motor (Arquitectura)
1. **Simulación de Entrada:** Se genera un lote de tickets de soporte técnico o reseñas de la App.
2. **Procesamiento Lingüístico:** El texto pasa por un escáner bilingüe. Si detecta insatisfacción (ej. *"Pésimo servicio"*), el modelo le asigna un puntaje compuesto negativo (ej. `-0.85`).
3. **Persistencia de Datos:** En lugar de mantener el reporte estancado en Excel, el script crea y alimenta una tabla SQL (`Resenas_Clientes`) dejándola lista para conectarse a un Dashboard de Power BI o Tableau.

## 💡 Impacto de Negocio
Demuestra la capacidad de unir el análisis avanzado (Machine Learning) con la fontanería de datos tradicional (SQL) para crear herramientas de monitoreo en tiempo real que previenen la pérdida de clientes (Churn Rate).
