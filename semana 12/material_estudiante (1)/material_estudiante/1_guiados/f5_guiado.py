"""FILTRO 5 · GUIADO — Columna nueva, elegir columnas y ordenar

PASOS
  1. Importe pandas y cargue el CSV en datos.
  2. Cree la columna "Saldo": nacimientos menos defunciones.
  3. saldo_bajo: con loc, filas con Saldo menor que 30000 y solo las columnas "Año" y "Saldo".
  4. ordenados: datos ordenados por "Saldo" de menor a mayor.
  5. Muestre saldo_bajo y las primeras 5 filas de ordenados.

CÓMO ENCONTRAR EL CSV (está en la misma carpeta que este archivo)
    from pathlib import Path
    RUTA = Path(__file__).parent / "nacimientos_defunciones.csv"

Compruebe: python verificar.py g5
"""

# Escriba TODO su código debajo de esta línea
import pandas as pd
import numpy as np

from pathlib import Path

def cargadatos(archivo = "nacimientos_defunciones.csv"):
  Ruta = Path(__file__).parent / archivo
  df= pd.read_csv(Ruta)
   
  return df


datos = cargadatos(archivo = "nacimientos_defunciones.csv")
datos ["Saldo"] = datos ["Nacimientos"] - datos ["Defunciones"]
print(datos.head())

filtro = datos["Saldo"] < 30000
columnas = ["Año", "Saldo"]
saldo_bajo = datos .loc[filtro  , columnas] 
ordenados = datos.sort_values("Saldo", ascending=True)

print("Nacimientos menores a 30000: \n", saldo_bajo)
print("Ordenados por Saldo: \n", ordenados.head(5))

ordenados = datos.sort_values("Saldo", ascending=False)
print("Ordenados por Saldo de mayor a menor: \n", ordenados.head(5))

filtro = datos["Saldo"].idxmin()
anio_min = datos.loc[filtro]

print(f"El año con menor saldo es: {anio_min['Año']} con un saldo de {anio_min['Saldo']:,.0f}")

filtro = datos["Saldo"].idxmax()
anio_max = datos.loc[filtro]

print(f"El año con mayor saldo es: {anio_max['Año']} con un saldo de {anio_max['Saldo']:,.0f}")

datos ["Cambio_anual"] = datos ["Saldo"].diff()
print(datos.head())