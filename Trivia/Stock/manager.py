import csv
import os

# Archivo CSV donde se guarda el stock de premios
RUTA_CSV = 'stock_premios.csv'

# Columnas del CSV en el orden que se escriben y leen
CAMPOS = ['Numero Premio', 'Probabilidad', 'Nombre Premio', 'Cantidad a entregar', 'Stock']


# ----------------------------
# Funciones auxiliares para parseo seguro
# ----------------------------

def _to_int(x, default=0):
    """
    Convierte a entero de forma segura.
    Si falla, devuelve default.
    """
    try:
        return int(str(x).strip())
    except Exception:
        return default

def _to_float(x, default=0.0):
    """
    Convierte a float de forma segura.
    Si falla, devuelve default.
    """
    try:
        return float(str(x).strip())
    except Exception:
        return default


# ----------------------------
# Funciones principales
# ----------------------------

def cargar_premios():
    """
    Lee todos los premios del CSV y devuelve una lista de diccionarios.
    Cada premio contiene:
      - Numero Premio
      - Probabilidad
      - Nombre Premio
      - Cantidad a entregar
      - Stock
    """
    if not os.path.exists(RUTA_CSV):
        # Si el CSV no existe, devolvemos lista vacía
        return []

    premios = []
    with open(RUTA_CSV, 'r', newline='', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        for row in reader:
            # Normalizamos los datos y casteamos a int/float donde corresponde
            p = {
                'Numero Premio': str(row.get('Numero Premio', '')).strip(),
                'Probabilidad': _to_float(row.get('Probabilidad', 0.0), 0.0),
                'Nombre Premio': str(row.get('Nombre Premio', '')).strip(),
                'Cantidad a entregar': _to_int(row.get('Cantidad a entregar', 1), 1),
                'Stock': _to_int(row.get('Stock', 0), 0),
            }
            premios.append(p)
    return premios


def guardar_premios(premios):
    """
    Guarda la lista de premios en el CSV.
    Sobrescribe el archivo completo con los datos actuales.
    """
    with open(RUTA_CSV, 'w', newline='', encoding='utf-8') as f:
        writer = csv.DictWriter(f, fieldnames=CAMPOS)
        writer.writeheader()  # Escribimos la primera fila con los nombres de columna
        for p in premios:
            # Escribimos cada fila del CSV con los datos correctos
            writer.writerow({
                'Numero Premio': p['Numero Premio'],
                'Probabilidad': p['Probabilidad'],
                'Nombre Premio': p['Nombre Premio'],
                'Cantidad a entregar': p['Cantidad a entregar'],
                'Stock': p['Stock'],
            })


def obtener_candidatos_para_random():
    """
    Devuelve solo los premios que tienen suficiente stock
    para cubrir su 'Cantidad a entregar'.
    Este método será llamado por RandomSelect o cualquier select
    que necesite candidatos disponibles.
    """
    premios = cargar_premios()
    # Filtramos: stock >= cantidad a entregar
    return [p for p in premios if p['Stock'] >= p['Cantidad a entregar']]


def descontar_stock_por_numero(numero_premio):
    """
    Descuenta del stock del premio indicado por su número
    y guarda los cambios en el CSV.
    
    Devuelve:
      - Diccionario con 'Nombre Premio' y 'Cantidad a entregar' si se pudo descontar
      - None si no hay stock suficiente o no se encontró el premio
    """
    premios = cargar_premios()
    for p in premios:
        if str(p['Numero Premio']) == str(numero_premio):
            ca = p['Cantidad a entregar']
            if p['Stock'] >= ca:
                # Restamos la cantidad a entregar del stock
                p['Stock'] = p['Stock'] - ca
                guardar_premios(premios)
                return {'Nombre Premio': p['Nombre Premio'], 'Cantidad a entregar': ca}
            else:
                # No hay stock suficiente
                return None
    # No se encontró el premio
    return None
