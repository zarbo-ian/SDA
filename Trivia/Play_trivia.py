import random
from Read_csv import preguntas

############
longitud = 4
############

def jugar_trivia(preguntas, cantidad):
    if cantidad > len(preguntas):
        cantidad = len(preguntas)
        print(f"Solo hay {cantidad} preguntas disponibles.")

    seleccionadas = random.sample(preguntas, cantidad)
    puntaje = 0

    print("\nComienza la trivia:\n")

    for idx, pregunta in enumerate(seleccionadas, 1):
        enunciado = pregunta[0]
        correcta = pregunta[1]
        opciones = pregunta[1:]
        random.shuffle(opciones)

        letras = ['A', 'B', 'C', 'D']
        mapa_opciones = dict(zip(letras, opciones))

        print(f"{idx}. {enunciado}")
        for letra in letras:
            print(f"   {letra}) {mapa_opciones[letra]}")

        eleccion = ""
        while eleccion not in letras:
            eleccion = input("Tu respuesta (A, B, C o D): ").upper()

        if mapa_opciones[eleccion] == correcta:
            print("✅ ¡Correcto!\n")
            puntaje += 1
        else:
            print(f"❌ Incorrecto. La respuesta correcta era: {correcta}\n")

    print(f"🎉 Trivia terminada. Tu puntaje: {puntaje}/{cantidad}")


# Ejecucion
if __name__ == "__main__":
    jugar_trivia(preguntas, longitud)
