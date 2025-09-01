import csv
import os

CSV_FILE = "estadisticas.csv"

def registrar_resultado(pregunta: str, correcta: bool):
    
    #Registra en el CSV la aparición de una pregunta y si fue respondida correctamente.
    
    existe = os.path.isfile(CSV_FILE)

    with open(CSV_FILE, mode="a", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)

        # Si el archivo no existía, escribimos cabecera
        if not existe:
            writer.writerow(["Pregunta", "Veces Mostrada", "Veces Correcta"])

        # Registramos una fila con 1 aparición y (1 o 0) si fue correcta
        writer.writerow([pregunta, 1, 1 if correcta else 0])


def consolidar_resultados():
    
    #Consolida el CSV en base a todas las filas, sumando repeticiones. Devuelve un diccionario {pregunta: (veces, correctas)}.
    
    resultados = {}

    if not os.path.isfile(CSV_FILE):
        return resultados

    with open(CSV_FILE, mode="r", newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            pregunta = row["Pregunta"]
            veces = int(row["Veces Mostrada"])
            correctas = int(row["Veces Correcta"])

            if pregunta not in resultados:
                resultados[pregunta] = [0, 0]

            resultados[pregunta][0] += veces
            resultados[pregunta][1] += correctas

    return resultados
