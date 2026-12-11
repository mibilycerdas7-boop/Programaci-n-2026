"""PROYECTO · PARTE 2 — analisis.py: responder preguntas
Cada función RECIBE la tabla por parámetro y DEVUELVE con return. No use print ni input
dentro de ellas, ni lea el CSV aquí.

  GUIADA
  filtrar_periodo(datos, inicio, fin)
      Registros con año entre inicio y fin (incluidos).

  RETOS
  anios_saldo_menor(datos, limite)
      La tabla ya trae la columna "Saldo". Devuelve las filas con Saldo menor que limite,
      solo con las columnas "Año" y "Saldo".

  resumen(datos)
      Devuelve un diccionario con estas claves exactas:
      "anios" (cantidad de registros), "total_nacimientos",
      "total_defunciones", "promedio_nacimientos"

  anio_mayor(datos, columna)
      Devuelve una tupla (año, valor) del registro con el valor más alto en esa columna.

CÓMO ENCONTRAR EL CSV (está en la misma carpeta que este archivo)
    from pathlib import Path
    RUTA = Path(__file__).parent / "nacimientos_defunciones.csv"

Al final, dentro de  if __name__ == "__main__":  pruebe sus funciones.

Compruebe: python verificar.py analisis
"""

# Escriba TODO su código debajo de esta línea

