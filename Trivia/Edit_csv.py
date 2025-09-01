import csv
import os

#ARCHIVO_CSV = "trivia_preguntas.csv"
carpeta_script = os.path.dirname(os.path.abspath(__file__))
ARCHIVO_CSV = os.path.join(carpeta_script, "trivia_preguntas.csv")


def crear_csv_si_no_existe(nombre_archivo):
    if not os.path.exists(nombre_archivo):
        with open(nombre_archivo, mode='w', newline='', encoding='utf-8') as archivo:
            escritor = csv.writer(archivo)
            escritor.writerow(["Pregunta", "Respuesta Correcta", "Incorrecta 1", "Incorrecta 2", "Incorrecta 3"])
        print(f"Archivo creado: {nombre_archivo}")
    else:
        print(f"Archivo ya existe: {nombre_archivo}")

def agregar_pregunta(nombre_archivo, pregunta, correcta, incorrecta1, incorrecta2, incorrecta3):
    with open(nombre_archivo, mode='a', newline='', encoding='utf-8') as archivo:
        escritor = csv.writer(archivo)
        escritor.writerow([pregunta, correcta, incorrecta1, incorrecta2, incorrecta3])
    print("Pregunta agregada exitosamente.")


#Ejecutación:
crear_csv_si_no_existe(ARCHIVO_CSV)

while True:
    print("\nAgregar nueva pregunta (o escribe 'salir' para terminar)")
    pregunta = input("Pregunta: ")
    if pregunta.lower() == 'salir':
        break
    correcta = input("Respuesta correcta: ")
    incorrecta1 = input("Respuesta incorrecta 1: ")
    incorrecta2 = input("Respuesta incorrecta 2: ")
    incorrecta3 = input("Respuesta incorrecta 3: ")

    agregar_pregunta(ARCHIVO_CSV, pregunta, correcta, incorrecta1, incorrecta2, incorrecta3)

print("Ruta completa del archivo:", os.path.abspath(ARCHIVO_CSV))
