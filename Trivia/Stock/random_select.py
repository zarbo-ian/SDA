import random
import manager  # importa directamente al manager

def entregar_premio():
    # 1) pedir candidatos al manager
    candidatos = manager.obtener_candidatos_para_random()
    if not candidatos:
        return {"premio": None, "cantidad": 0}

    # 2) elegir uno al azar (por ahora probabilidad uniforme)
    elegido = random.choice(candidatos)

    # 3) avisar al manager para que descuente stock y persista
    res = manager.descontar_stock_por_numero(elegido['Numero Premio'])
    if not res:
        # Si falló (carrera o stock cambió), devolvemos que no hay
        return {"premio": None, "cantidad": 0}

    return {"premio": res['Nombre Premio'], "cantidad": res['Cantidad a entregar']}

