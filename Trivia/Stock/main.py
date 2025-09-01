from random_select import entregar_premio

def main():
    resultado = entregar_premio()
    if resultado['premio'] is None:
        print("No quedan premios disponibles para entregar.")
    else:
        print(f"Premio entregado: {resultado['premio']} (cantidad: {resultado['cantidad']})")

if __name__ == "__main__":
    main()
