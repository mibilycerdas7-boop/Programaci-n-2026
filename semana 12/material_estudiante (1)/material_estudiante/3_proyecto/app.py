"""PROYECTO · PARTE 3 (GUIADA) — app.py: menú y gráfico
Aquí se unen sus módulos: importe lo necesario de datos y de analisis.

  graficar(datos, archivo)
      Con datos.plot dibuje "Nacimientos" y "Defunciones" según "Año", con título.
      Etiquete el eje Y, guarde la imagen en "archivo" (plt.savefig)
      y devuelva el resultado de datos.plot.
      Necesita:  import matplotlib.pyplot as plt

  main()
      Cargue los datos (si es None, termine) y agregue el saldo. Repita este menú:
        1. Resumen general
        2. Ver un periodo           (pide año inicial y final)
        3. Años con saldo menor que un límite
        4. Año récord de nacimientos y de defunciones
        5. Gráfico                  (graficar y luego plt.show())
        0. Salir
      Si escriben letras donde va un número, el programa no debe caerse (try/except ValueError).
      Si la opción no existe, avise.

CÓMO ENCONTRAR EL CSV (está en la misma carpeta que este archivo)
    from pathlib import Path
    RUTA = Path(__file__).parent / "nacimientos_defunciones.csv"

Llame a main() dentro de  if __name__ == "__main__":

Ejecute: python 3_proyecto/app.py
Compruebe: python verificar.py app
"""

# Escriba TODO su código debajo de esta línea

