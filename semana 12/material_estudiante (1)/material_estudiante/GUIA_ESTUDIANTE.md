# Semana 12 — Nacimientos y defunciones: filtros y miniproyecto

Con datos anuales de 1950 a 2024 (`nacimientos_defunciones.csv`) practicará filtros de Pandas y
después armará un programa pequeño con esos filtros. **Todos los archivos `.py` están vacíos:
usted digita todo el código.**

## Antes de empezar

1. Descomprima la carpeta y ábrala en Visual Studio Code (**Archivo → Abrir carpeta**).
2. Abra la terminal (**Terminal → Nuevo terminal**). Debe quedar ubicada en `material_estudiante`.
3. Instale las bibliotecas: `python -m pip install pandas matplotlib`

## Carpetas

```text
material_estudiante/
├── 1_guiados/     f1 a f5  (con el docente)
├── 2_retos/       f1 a f5  (usted solo)
├── 3_proyecto/    datos.py, analisis.py, app.py
└── verificar.py
```

Cada carpeta tiene su copia de `nacimientos_defunciones.csv`. No mueva ni cambie el nombre de los archivos.

## Cómo encontrar el CSV

Escriba esto al inicio de cada archivo que lea los datos. Así funciona con el botón ▶ y desde
cualquier terminal:

```python
from pathlib import Path
RUTA = Path(__file__).parent / "nacimientos_defunciones.csv"
```

`__file__` es su archivo `.py` y `.parent` es la carpeta donde está.

## Cómo se trabaja cada archivo

1. Lea **completas** las instrucciones que están al inicio del archivo.
2. Escriba su código debajo. Use **exactamente** los nombres de variables y funciones pedidos.
3. Guarde (`Ctrl + S`) y ejecute: `python 1_guiados/f1_guiado.py` (o el botón ▶)
4. Compruebe: `python verificar.py g1`
5. Si sale ✘, lea el mensaje, corrija y vuelva a comprobar.

| Tipo | Qué hace usted |
|---|---|
| **Guiado** | El docente escribe y explica; usted digita al mismo tiempo. |
| **Reto** | Usted solo. Use el guiado anterior como apoyo, pero la pregunta es distinta. |

Los guiados se pueden revisar y consultar; cada archivo de filtros es independiente, así que si uno
no le sale, puede continuar con el siguiente.

## Ruta

| Orden | Archivo | Tema | Verificar |
|---:|---|---|---|
| 1 | `1_guiados/f1_guiado.py`, `2_retos/f1_reto.py` | Cargar y mirar | `g1`, `r1` |
| 2 | `1_guiados/f2_guiado.py`, `2_retos/f2_reto.py` | Columnas y cálculos | `g2`, `r2` |
| 3 | `1_guiados/f3_guiado.py`, `2_retos/f3_reto.py` | Una condición | `g3`, `r3` |
| 4 | `1_guiados/f4_guiado.py`, `2_retos/f4_reto.py` | Dos condiciones | `g4`, `r4` |
| 5 | `1_guiados/f5_guiado.py`, `2_retos/f5_reto.py` | Columna nueva, `loc`, ordenar | `g5`, `r5` |
| 6 | `3_proyecto/datos.py` | Proyecto: cargar y preparar | `datos` |
| 7 | `3_proyecto/analisis.py` | Proyecto: funciones de análisis | `analisis` |
| 8 | `3_proyecto/app.py` | Proyecto: menú y gráfico | `app` |

El proyecto se hace en ese orden, porque `app.py` usa los otros dos archivos.

## Si algo falla

| Mensaje | Revise |
|---|---|
| `No such file or directory` con el CSV | Use `RUTA`, como se explica arriba. |
| `can't open file ... verificar.py` | La terminal no está en `material_estudiante`. |
| `NameError` | Escribió mal un nombre o no lo creó antes de usarlo. |
| `KeyError: 'Ano'` | La columna se llama `Año`, con ñ y mayúscula. |
| `truth value of a Series is ambiguous` | Use `&` o `|` (no `and`, `or`) y paréntesis en cada condición. |
| `no devuelve nada` | Falta `return` en la función. |

## Reglas

- Digite usted mismo: no copie y pegue.
- El verificador prueba su código también con **otros datos**; los resultados escritos a mano no pasan.
- Al cerrar cada bloque habrá un **cambio en vivo** de 5 minutos.
- Si recibe ayuda (compañero, documentación o IA), debe poder **explicar cada línea**.

## Qué se entrega

1. La carpeta con sus archivos `.py` completos.
2. Captura de `python verificar.py` (revisa todo).
3. La imagen `3_proyecto/grafico.png` y dos oraciones: ¿qué muestra y desde cuándo cambia la tendencia?
