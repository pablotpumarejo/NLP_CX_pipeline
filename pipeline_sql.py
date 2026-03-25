# -*- coding: utf-8 -*-
"""
Created on Wed Mar 25 14:37:33 2026

@author: pablo
"""
import pandas as pd
import sqlite3

print("🛢️ Iniciando el Pipeline de Ingeniería de Datos (ETL)...")

# ==========================================
# 1. EXTRACT (Extraer los datos procesados por la IA)
# ==========================================
print("📂 Leyendo el reporte ejecutivo de Excel...")
df = pd.read_excel("Reporte_Ejecutivo_CX_PRO.xlsx")

# ==========================================
# 2. TRANSFORM (Limpieza para SQL)
# ==========================================
# A SQL no le gustan los espacios en los nombres de las columnas, 
# pero nuestro Excel ya está limpio, así que pasamos directo a la carga.

# ==========================================
# 3. LOAD (Cargar a la Base de Datos SQL)
# ==========================================
print("🔌 Conectando al motor SQL...")
# Esto creará un archivo .db (tu base de datos) automáticamente
conexion = sqlite3.connect("base_de_datos_cx.db")

print("💾 Inyectando registros en la tabla 'Resenas_Clientes'...")
# Mandamos todo el dataframe de Pandas directo a SQL
df.to_sql(name="Resenas_Clientes", con=conexion, if_exists="replace", index=False)

# ==========================================
# 4. LA PRUEBA DE FUEGO (Consultando con lenguaje SQL)
# ==========================================
print("\n🔎 Ejecutando consulta SQL para encontrar clientes enojados...")

# Escribimos un query real de SQL
query = """
SELECT ID_Cliente, Comentario 
FROM Resenas_Clientes 
WHERE Veredicto_IA = '🔴 Negativo'
"""

# Le pedimos a Pandas que ejecute el query en nuestra nueva base de datos
clientes_en_riesgo = pd.read_sql_query(query, conexion)

conexion.close()

print("-" * 40)
print("🚨 ALERTA: Clientes que requieren atención inmediata hoy:")
print(clientes_en_riesgo)
print("-" * 40)
print("✅ Base de datos creada y consulta SQL ejecutada con éxito.")

