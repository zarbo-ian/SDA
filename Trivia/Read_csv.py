import csv
import os

# Obtener la ruta absoluta del archivo CSV en la misma carpeta del script
carpeta_script = os.path.dirname(os.path.abspath(__file__))
ARCHIVO_CSV = os.path.join(carpeta_script, "trivia_preguntas.csv")

def leer_preguntas(nombre_archivo):
    preguntas = []

    if not os.path.exists(nombre_archivo):
        print("El archivo no existe:", nombre_archivo)
        return preguntas

    with open(nombre_archivo, mode='r', encoding='utf-8') as archivo:
        lector = csv.reader(archivo)
        next(lector)
        for fila in lector:
            if True:
                preguntas.append(fila)
            else:
                print("Fila con formato incorrecto:", fila)

    return preguntas

# Ejecucion
preguntas = leer_preguntas(ARCHIVO_CSV)

# Mostrar resultado
for i, p in enumerate(preguntas, 1):
    print(f"{i}. {p[0]}")
    print(f"   Correcta: {p[1]}")
    if len(p) == 5:
        print(f"   Incorrectas: {p[2]}, {p[3]}, {p[4]}")
    else:(f"   Incorrecta: {p[2]}")
    print()
