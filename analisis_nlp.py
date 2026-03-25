# -*- coding: utf-8 -*-
"""
Created on Wed Mar 25 14:29:55 2026

@author: pablo
"""
import pandas as pd
from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer
from deep_translator import GoogleTranslator

print("🧠 Iniciando el Cerebro Lingüístico PRO (IA + Traductor)...")

print("📂 Abriendo la base de datos de clientes...")
df = pd.read_excel("comentarios_clientes.xlsx")

analizador = SentimentIntensityAnalyzer()
traductor = GoogleTranslator(source='es', target='en')

# ==========================================
# LA NUEVA LÓGICA DE NEGOCIO (EL PIPELINE)
# ==========================================
def clasificar_emocion_pro(texto_espanol):
    try:
        # 1. Traducimos el texto de español a inglés al vuelo
        texto_ingles = traductor.translate(texto_espanol)
        
        # 2. La IA (que habla inglés) ahora sí puede calificarlo bien
        calificacion = analizador.polarity_scores(texto_ingles)
        puntaje_final = calificacion['compound']
        
        # 3. Reglas de clasificación
        if puntaje_final >= 0.05:
            return "🟢 Positivo"
        elif puntaje_final <= -0.05:
            return "🔴 Negativo"
        else:
            return "🟡 Neutral"
    except:
        return "⚪ Error de Traducción"

# ==========================================
# EJECUCIÓN MASIVA
# ==========================================
print("⚡ Traduciendo y clasificando las reseñas... (Esto toma un par de segundos)")

# Aplicamos la nueva función inteligente
df["Veredicto_IA"] = df["Comentario"].apply(clasificar_emocion_pro)

# Guardamos el resultado final
archivo_final = "Reporte_Ejecutivo_CX_PRO.xlsx"
df.to_excel(archivo_final, index=False)

print(f"\n✅ ¡Misión Cumplida! Se ha generado el archivo: {archivo_final}")
print("=" * 40)
print("📊 EL VERDADERO RESUMEN GERENCIAL DE HOY:")
print(df["Veredicto_IA"].value_counts())
print("=" * 40)