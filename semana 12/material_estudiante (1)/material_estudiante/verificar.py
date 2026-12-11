"""Verificador de la Semana 12. Dice qué falta, pero no muestra la solución.

    python verificar.py            revisa todo
    python verificar.py g1 r1      revisa el filtro 1 (guiado y reto); hay del 1 al 5
    python verificar.py datos      revisa datos.py  (también: analisis, app)

Cada archivo se prueba con los datos reales y con OTROS datos distintos: los resultados deben
calcularse con código, no escribirse a mano.
"""
import builtins
import contextlib
import csv
import importlib
import io
import os
import runpy
import shutil
import sys
import tempfile
from pathlib import Path

BASE = Path(__file__).resolve().parent
CSV = "nacimientos_defunciones.csv"
CARPETAS = ("1_guiados", "2_retos", "3_proyecto")
sys.dont_write_bytecode = True


class Falla(Exception):
    pass


def leer(ruta):
    with open(ruta, encoding="utf-8-sig") as archivo:
        return [{k: int(v) for k, v in fila.items()} for fila in csv.DictReader(archivo)]


def otros_datos(filas):
    return [{"Año": f["Año"],
             "Nacimientos": f["Nacimientos"] + f["Año"] * 7919 % 9973 - 4000,
             "Defunciones": f["Defunciones"] + f["Año"] * 104729 % 4999 - 2000}
            for f in filas[2:-1]]    # cambian también la cantidad y los años


def pedir(variables, nombre):
    if nombre not in variables:
        raise Falla(f"falta crear {nombre}")
    return variables[nombre]


def numero(variables, nombre, esperado):
    valor = pedir(variables, nombre)
    try:
        correcto = abs(float(valor) - esperado) < 0.01
    except (TypeError, ValueError):
        raise Falla(f"{nombre} debe ser un número")
    if not correcto:
        raise Falla(f"{nombre} no da el valor correcto")


def tabla(valor, nombre, filas, columnas=None, ordenada=False):
    """Comprueba que la tabla tenga los años esperados y las columnas pedidas."""
    if not hasattr(valor, "columns"):
        raise Falla(f"{nombre} debe ser una tabla (DataFrame)")
    if columnas and list(valor.columns) != columnas:
        raise Falla(f"{nombre} debe tener las columnas {columnas}")
    if "Año" not in valor.columns:
        raise Falla(f"{nombre} debe incluir la columna Año")
    obtenidos = [int(a) for a in valor["Año"]]
    esperados = [f["Año"] for f in filas]
    if not ordenada:
        obtenidos, esperados = sorted(obtenidos), sorted(esperados)
    if obtenidos != esperados:
        raise Falla(f"{nombre} no tiene las filas correctas "
                    f"(tiene {len(obtenidos)}, se esperaban {len(esperados)}); revise la condición")
    por_anio = {f["Año"]: f for f in filas}
    for columna in valor.columns:
        for anio, dato in zip(valor["Año"], valor[columna]):
            esperado = por_anio[int(anio)].get(columna)
            if esperado is not None and abs(float(dato) - esperado) > 0.01:
                raise Falla(f"la columna {columna} de {nombre} no tiene los valores correctos")


def total(filas, columna):
    return sum(f[columna] for f in filas)


def con_calculos(filas):
    return [{**f, "Saldo": f["Nacimientos"] - f["Defunciones"],
             "Razon": f["Nacimientos"] / f["Defunciones"]} for f in filas]


def donde(filas, condicion):
    return [f for f in filas if condicion(f)]


# ------------------------------------------------------------------ filtros
def g1(v, filas):
    tabla(pedir(v, "datos"), "datos", filas)


def r1(v, filas):
    numero(v, "total_filas", len(filas))
    numero(v, "primer_anio", min(f["Año"] for f in filas))
    numero(v, "ultimo_anio", max(f["Año"] for f in filas))
    tabla(pedir(v, "ultimos"), "ultimos", filas[-5:])


def g2(v, filas):
    tabla(pedir(v, "tabla"), "tabla", filas, ["Año", "Nacimientos"])
    numero(v, "promedio_nacimientos", total(filas, "Nacimientos") / len(filas))
    numero(v, "max_nacimientos", max(f["Nacimientos"] for f in filas))


def r2(v, filas):
    tabla(pedir(v, "tabla_defunciones"), "tabla_defunciones", filas, ["Año", "Defunciones"])
    numero(v, "total_defunciones", total(filas, "Defunciones"))
    numero(v, "promedio_defunciones", total(filas, "Defunciones") / len(filas))
    numero(v, "max_defunciones", max(f["Defunciones"] for f in filas))
    numero(v, "min_defunciones", min(f["Defunciones"] for f in filas))


def g3(v, filas):
    tabla(pedir(v, "desde_2010"), "desde_2010", donde(filas, lambda f: f["Año"] >= 2010))
    tabla(pedir(v, "muchos_nacimientos"), "muchos_nacimientos",
          donde(filas, lambda f: f["Nacimientos"] > 80000))


def r3(v, filas):
    anio = pedir(v, "MI_ANIO")
    if not isinstance(anio, int) or not 1950 <= anio <= 2024:
        raise Falla("MI_ANIO debe ser un número entero entre 1950 y 2024")
    tabla(pedir(v, "desde_mi_anio"), "desde_mi_anio", donde(filas, lambda f: f["Año"] >= anio))
    tabla(pedir(v, "muchas_defunciones"), "muchas_defunciones",
          donde(filas, lambda f: f["Defunciones"] > 25000))
    tabla(pedir(v, "registro_2020"), "registro_2020", donde(filas, lambda f: f["Año"] == 2020))


def g4(v, filas):
    tabla(pedir(v, "noventas"), "noventas", donde(filas, lambda f: 1990 <= f["Año"] <= 1999))
    tabla(pedir(v, "extremos"), "extremos",
          donde(filas, lambda f: f["Nacimientos"] > 80000 or f["Defunciones"] > 25000))
    tabla(pedir(v, "setentas"), "setentas", donde(filas, lambda f: 1970 <= f["Año"] <= 1979))


def r4(v, filas):
    tabla(pedir(v, "dos_mil"), "dos_mil", donde(filas, lambda f: 2000 <= f["Año"] <= 2009))
    tabla(pedir(v, "criticos"), "criticos",
          donde(filas, lambda f: f["Nacimientos"] < 60000 and f["Defunciones"] > 25000))
    tabla(pedir(v, "orillas"), "orillas",
          donde(filas, lambda f: f["Año"] < 1955 or f["Año"] > 2020))
    tabla(pedir(v, "intermedios"), "intermedios",
          donde(filas, lambda f: f["Año"] >= 2000 and 70000 <= f["Nacimientos"] <= 75000))


def g5(v, filas):
    filas = con_calculos(filas)
    tabla(pedir(v, "saldo_bajo"), "saldo_bajo",
          donde(filas, lambda f: f["Saldo"] < 30000), ["Año", "Saldo"])
    tabla(pedir(v, "ordenados"), "ordenados",
          sorted(filas, key=lambda f: f["Saldo"]), ordenada=True)


def r5(v, filas):
    filas = con_calculos(filas)
    tabla(pedir(v, "pocos"), "pocos", donde(filas, lambda f: f["Razon"] < 2), ["Año", "Razon"])
    mayores = sorted(filas, key=lambda f: f["Nacimientos"], reverse=True)[:5]
    tabla(pedir(v, "top5"), "top5", mayores, ["Año", "Nacimientos"], ordenada=True)
    numero(v, "anio_menor_saldo", min(filas, key=lambda f: f["Saldo"])["Año"])


# ------------------------------------------------------------------ proyecto
def funcion(modulo, nombre):
    if not hasattr(modulo, nombre):
        raise Falla(f"falta la función {nombre}")
    return getattr(modulo, nombre)


def devuelve(valor, nombre):
    if valor is None:
        raise Falla(f"{nombre} no devuelve nada; ¿falta el return?")
    return valor


def probar_datos(modulo, filas, ruta):
    cargar = funcion(modulo, "cargar_datos")
    original = devuelve(cargar(str(ruta)), "cargar_datos")
    tabla(original, "cargar_datos", filas)
    if cargar("archivo_que_no_existe.csv") is not None:
        raise Falla("con un archivo inexistente cargar_datos debe devolver None")
    nueva = devuelve(funcion(modulo, "agregar_saldo")(original), "agregar_saldo")
    tabla(nueva, "agregar_saldo", con_calculos(filas))
    if "Saldo" not in nueva.columns:
        raise Falla("agregar_saldo debe crear la columna Saldo")
    if "Saldo" in original.columns:
        raise Falla("agregar_saldo cambió la tabla original; trabaje sobre una copia")


def probar_analisis(modulo, filas, ruta):
    import pandas as pd
    filas = con_calculos(filas)
    datos = pd.DataFrame(filas).drop(columns="Razon")
    filtrar = funcion(modulo, "filtrar_periodo")
    for inicio, fin in ((1983, 1991), (2017, 2017)):
        tabla(devuelve(filtrar(datos, inicio, fin), "filtrar_periodo"), "filtrar_periodo",
              donde(filas, lambda f: inicio <= f["Año"] <= fin))
    menores = funcion(modulo, "anios_saldo_menor")
    for limite in (41000, 52500):
        tabla(devuelve(menores(datos, limite), "anios_saldo_menor"), "anios_saldo_menor",
              donde(filas, lambda f: f["Saldo"] < limite), ["Año", "Saldo"])
    parte = filas[10:33]
    resultado = devuelve(funcion(modulo, "resumen")(datos.iloc[10:33]), "resumen")
    if not isinstance(resultado, dict):
        raise Falla("resumen debe devolver un diccionario")
    numero(resultado, "anios", len(parte))
    numero(resultado, "total_nacimientos", total(parte, "Nacimientos"))
    numero(resultado, "total_defunciones", total(parte, "Defunciones"))
    numero(resultado, "promedio_nacimientos", total(parte, "Nacimientos") / len(parte))
    for columna in ("Nacimientos", "Defunciones", "Saldo"):
        mejor = max(parte, key=lambda f: f[columna])
        valor = devuelve(funcion(modulo, "anio_mayor")(datos.iloc[10:33], columna), "anio_mayor")
        if not isinstance(valor, tuple) or valor != (mejor["Año"], mejor[columna]):
            raise Falla("anio_mayor debe devolver la tupla (año, valor) del máximo de la columna")


def probar_app(modulo, filas, ruta):
    import matplotlib.pyplot as plt
    datos = importlib.import_module("pandas").read_csv(ruta)
    with tempfile.TemporaryDirectory() as carpeta:
        imagen = Path(carpeta) / "prueba.png"
        ejes = devuelve(funcion(modulo, "graficar")(datos, str(imagen)), "graficar")
        if not imagen.exists():
            raise Falla("graficar debe guardar la imagen en el archivo recibido")
        if not hasattr(ejes, "get_lines") or len(ejes.get_lines()) != 2:
            raise Falla("el gráfico debe tener dos líneas y devolver el resultado de datos.plot")
        if not ejes.get_title() or not ejes.get_ylabel():
            raise Falla("al gráfico le falta el título o la etiqueta del eje Y")
    plt.close("all")

    # Se recorre el menú simulando lo que escribiría una persona.
    teclas = iter(["1", "2", "2000", "2005", "3", "abc", "3", "30000", "4", "9", "0"])
    entrada_real, mostrar_real = builtins.input, plt.show
    builtins.input = lambda mensaje="": next(teclas)
    plt.show = lambda *a, **k: None
    try:
        funcion(modulo, "main")()
    except StopIteration:
        raise Falla("el menú no termina con la opción 0")
    except ValueError:
        raise Falla("el programa se cae al escribir letras donde va un número")
    finally:
        builtins.input, plt.show = entrada_real, mostrar_real
    if next(teclas, None) is not None:
        raise Falla("el menú terminó antes de elegir la opción 0; revise que main cargue el CSV con RUTA")


FILTROS = {"g1": g1, "r1": r1, "g2": g2, "r2": r2, "g3": g3, "r3": r3,
           "g4": g4, "r4": r4, "g5": g5, "r5": r5}
PROYECTO = {"datos": probar_datos, "analisis": probar_analisis, "app": probar_app}


def archivo_de(clave):
    if clave in PROYECTO:
        return f"3_proyecto/{clave}.py"
    if clave[0] == "g":
        return f"1_guiados/f{clave[1]}_guiado.py"
    return f"2_retos/f{clave[1]}_reto.py"


def revisar(clave, raiz, filas):
    """Ejecuta el archivo que está dentro de raiz, parado en otra carpeta."""
    ruta = raiz / archivo_de(clave)
    if not (ruta.parent / CSV).exists():
        raise Falla(f"falta {CSV} en la carpeta {ruta.parent.name}")
    for modulo in PROYECTO:
        sys.modules.pop(modulo, None)
    sys.path.insert(0, str(ruta.parent))
    try:
        with tempfile.TemporaryDirectory() as ajena:
            os.chdir(ajena)
            try:
                with contextlib.redirect_stdout(io.StringIO()):
                    if clave in FILTROS:
                        variables = runpy.run_path(str(ruta), run_name="__main__")
                        FILTROS[clave](variables, filas)
                    else:
                        PROYECTO[clave](importlib.import_module(clave), filas, ruta.parent / CSV)
            finally:
                os.chdir(BASE)
    finally:
        sys.path.remove(str(ruta.parent))


def main():
    os.environ["MPLBACKEND"] = "Agg"   # los gráficos no abren ventanas durante la revisión
    try:
        import matplotlib  # noqa: F401
        import pandas  # noqa: F401
    except ImportError:
        sys.exit("Falta instalar:  python -m pip install pandas matplotlib")
    claves = sys.argv[1:] or list(FILTROS) + list(PROYECTO)
    desconocidas = [c for c in claves if c not in FILTROS and c not in PROYECTO]
    if desconocidas:
        sys.exit(f"No conozco {desconocidas}. Use g1-g5, r1-r5, datos, analisis o app.")
    reales = leer(BASE / CARPETAS[0] / CSV)
    logradas = 0
    with tempfile.TemporaryDirectory() as temporal:
        # Copia de las carpetas de trabajo, pero con otros datos en cada CSV.
        alterna = Path(temporal)
        cambiados = otros_datos(reales)
        for carpeta in CARPETAS:
            shutil.copytree(BASE / carpeta, alterna / carpeta)
            with open(alterna / carpeta / CSV, "w", encoding="utf-8", newline="") as salida:
                escritor = csv.DictWriter(salida, fieldnames=list(cambiados[0]))
                escritor.writeheader()
                escritor.writerows(cambiados)
        for clave in claves:
            nombre = f"{clave:<9}{archivo_de(clave)}"
            etapa = "reales"
            try:
                revisar(clave, BASE, reales)
                etapa = "otros"
                revisar(clave, alterna, cambiados)
            except (Exception, SystemExit) as error:
                if isinstance(error, Falla):
                    mensaje = str(error)
                else:
                    mensaje = f"error {type(error).__name__}: {error}"
                if isinstance(error, FileNotFoundError):
                    mensaje += '\n      Use RUTA = Path(__file__).parent / "nacimientos_defunciones.csv"'
                elif etapa == "otros":
                    mensaje += " (con otros datos: calcule con código, sin valores a mano)"
                print(f"  ✘ {nombre}: {mensaje}")
            else:
                logradas += 1
                print(f"  ✔ {nombre}")
    print(f"\nLogrado: {logradas} de {len(claves)}")


if __name__ == "__main__":
    main()
