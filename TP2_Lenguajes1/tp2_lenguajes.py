import csv
import os
import json
from datetime import datetime
from collections import Counter, defaultdict

# Configuración base
archivo_de_entrada = "actividad_2.csv"
carpeta_de_salida = "salida"
csv_salida = os.path.join(carpeta_de_salida, "entrenamientos_por_campeon.csv")
json_salida = os.path.join(carpeta_de_salida, "resumen_entrenamientos.json")

dias_es = {
    "Monday": "Lunes",
    "Tuesday": "Martes",
    "Wednesday": "Miércoles",
    "Thursday": "Jueves",
    "Friday": "Viernes",
    "Saturday": "Sábado",
    "Sunday": "Domingo",
}
orden_dias = ["Lunes", "Martes", "Miércoles", "Jueves", "Viernes", "Sábado", "Domingo"]

# Formatos posibles del timestamp
formatos_fecha = [
    "%Y-%m-%d %H:%M:%S",
    "%Y-%m-%d %H:%M",
    "%d/%m/%Y %H:%M:%S",
    "%d/%m/%Y %H:%M",
]

def convertir_fecha(texto):
    texto = texto.strip()
    for formato in formatos_fecha:
        try:
            return datetime.strptime(texto, formato)
        except ValueError:
            continue
    raise ValueError(f"Formato de fecha no reconocido: {texto}")

# 1. Leer CSV con DictReader
registros = []
with open(archivo_de_entrada, "r", newline="", encoding="utf-8") as archivo:
    lector = csv.DictReader(archivo)
    for fila in lector:
        fecha = convertir_fecha(fila["timestamp"])
        dia_en = fecha.strftime("%A")
        dia_traducido = dias_es.get(dia_en, dia_en)

        registros.append({
            "fecha": fecha,
            "dia_es": dia_traducido,
            "campeon": (fila.get("campeon") or "").strip(),
            "actividad": (fila.get("actividad") or "").strip(),
            "entrenador": (fila.get("entrenador") or "").strip(),
        })

# 2. Días con más entrenamientos 
conteo_por_dia = Counter(r["dia_es"] for r in registros)
max_sesiones = max(conteo_por_dia.values()) if conteo_por_dia else 0
dias_con_mas = [d for d, n in conteo_por_dia.items() if n == max_sesiones]
dias_con_mas = sorted(dias_con_mas, key=lambda d: orden_dias.index(d))

# 3. Días entre el primero y el último entrenamiento
fechas = [r["fecha"] for r in registros]
if fechas:
    primera_fecha = min(fechas)
    ultima_fecha = max(fechas)
    dias_transcurridos = (ultima_fecha - primera_fecha).days
else:
    primera_fecha = ultima_fecha = None
    dias_transcurridos = 0

# 4. Campeón con más entrenamientos
conteo_campeones = Counter(r["campeon"] for r in registros)
if conteo_campeones:
    campeon_top, cantidad_top = conteo_campeones.most_common(1)[0]
else:
    campeon_top, cantidad_top = "Ninguno", 0

# 5. Promedio de entrenamientos por cada día de la semana
semanas_presentes = set()
for r in registros:
    iso = r["fecha"].isocalendar()  
    semanas_presentes.add((iso[0], iso[1]))
cantidad_semanas = len(semanas_presentes) if semanas_presentes else 1

promedio_por_dia = {}
for dia in orden_dias:
    promedio_por_dia[dia] = round(conteo_por_dia.get(dia, 0) / cantidad_semanas, 2)

# 6. Campeón que más entrena fines de semana
finde_campeones = [r["campeon"] for r in registros if r["dia_es"] in ("Sábado", "Domingo")]
conteo_finde = Counter(finde_campeones)
if conteo_finde:
    campeon_finde, sesiones_finde = conteo_finde.most_common(1)[0]
else:
    campeon_finde, sesiones_finde = "Ninguno", 0

# 7. Crear carpeta de salida y generar CSV por campeón
os.makedirs(carpeta_de_salida, exist_ok=True)
with open(csv_salida, "w", newline="", encoding="utf-8") as archivo_csv:
    escritor = csv.writer(archivo_csv)
    escritor.writerow(["Campeón", "Cantidad"])
    for campeon, cantidad in sorted(conteo_campeones.items(), key=lambda x: (-x[1], x[0])):
        escritor.writerow([campeon, cantidad])

# 8. Generar JSON 
detalle_por_dia = defaultdict(lambda: Counter())
for r in registros:
    detalle_por_dia[r["dia_es"]][r["campeon"]] += 1

resumen = {
    "total_registros": len(registros),
    "detalle_por_dia": {dia: dict(cnt) for dia, cnt in detalle_por_dia.items()}
}

with open(json_salida, "w", encoding="utf-8") as archivo_json:
    json.dump(resumen, archivo_json, indent=4, ensure_ascii=False)

# 9. resultados
print(f"Registros total: {len(registros)}")
print(f"Dias con mas entrenamientos: {dias_con_mas} ({max_sesiones} sesiones)")
print(f"Dias entre primer y ultimo entrenamiento: {dias_transcurridos}")
print(f"Campeon con maas entrenamientos: {campeon_top} ({cantidad_top} sesiones)")
print("Promedio de entrenamientos -por cada dia de la semana-:")
for d in orden_dias:
    print(f"  - {d}: {promedio_por_dia[d]}")
print(f"Campeón que más entrena los fines de semana: {campeon_finde} ({sesiones_finde} sesiones)")
print(f"CSV generado: {csv_salida}")
print(f"JSON generado: {json_salida}")
