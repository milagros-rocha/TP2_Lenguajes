# Análisis de entrenamientos con la librería estándar de Python

Trabajo práctico de la materia Lenguajes. El programa lee un archivo CSV con registros de entrenamientos de campeones de un juego y calcula estadísticas, sin usar librerías externas: solo `csv`, `json`, `datetime` y `collections`.

## Qué hace

A partir de `actividad_2.csv` (fecha y hora, campeón, actividad y entrenador), el programa:

- muestra por consola el día o los días de la semana con más entrenamientos,
- calcula los días transcurridos entre la primera y la última sesión,
- informa qué campeón entrenó más,
- genera en la carpeta `salida/` dos archivos:
  - `entrenamientos_por_campeon.csv`: cantidad total de entrenamientos por campeón,
  - `resumen_entrenamientos.json`: total de registros y detalle por día de la semana.

## Cómo ejecutarlo

Requiere Python 3. No hay que instalar nada.

```bash
git clone https://github.com/milagros-rocha/TP2_Lenguajes.git
cd TP2_Lenguajes/TP2_Lenguajes1
python tp2_lenguajes.py
```

## Estructura

```
TP2_Lenguajes1/
  tp2_lenguajes.py     Programa principal
  actividad_2.csv      Datos de entrada
  salida/              Archivos generados
```
