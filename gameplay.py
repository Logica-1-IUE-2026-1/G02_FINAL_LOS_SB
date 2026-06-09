# =============================================================================
# gameplay.py - Motor de juego y evaluación analítica de manos
# =============================================================================
from datetime import datetime
import mazo
import database

def mostrar_cartas(mano):
    print("\nCartas del jugador:")
    for carta in mano:
        print(f"- {carta['valor']} de {carta['palo']}")

def contar_valores(mano):
    valores = {}
    for carta in mano:
        valor = carta['valor']
        valores[valor] = valores.get(valor, 0) + 1
    return valores

def es_par(mano):
    valores = contar_valores(mano)
    return any(v == 2 for v in valores.values())

def es_doble_par(mano):
    valores = contar_valores(mano)
    contador = sum(1 for v in valores.values() if v == 2)
    return contador == 2

def es_trio(mano):
    valores = contar_valores(mano)
    return any(v == 3 for v in valores.values())

def es_poker(mano):
    valores = contar_valores(mano)
    return any(v == 4 for v in valores.values())

def es_color(mano):
    palo_inicial = mano[0]['palo']
    return all(carta['palo'] == palo_inicial for carta in mano)

def es_full_house(mano):
    valores = contar_valores(mano)
    valores_lista = list(valores.values())
    return (2 in valores_lista) and (3 in valores_lista)

def es_escalera(mano):
    # Usamos el diccionario de mazo para convertir los valores a números ordenables
    numeros = sorted([mazo.VALOR_NUMERICO[carta['valor']] for carta in mano])
    
    # Validamos si son consecutivos secuenciales
    return (numeros[1] == numeros[0] + 1 and
            numeros[2] == numeros[1] + 1 and
            numeros[3] == numeros[2] + 1 and
            numeros[4] == numeros[3] + 1)

def es_carta_alta(mano):
    return not (es_par(mano) or es_doble_par(mano) or es_trio(mano) or 
                es_escalera(mano) or es_color(mano) or es_full_house(mano) or es_poker(mano))

def evaluar_mano(mano):
    """Evalúa la mano y retorna (Nombre de Combinación, Puntos base, Resultado)"""
    if es_poker(mano):
        return "Poker", 500, "Gano"
    elif es_full_house(mano):
        return "Full House", 400, "Gano"
    elif es_color(mano):
        return "Color", 350, "Gano"
    elif es_escalera(mano):
        return "Escalera", 300, "Gano"
    elif es_trio(mano):
        return "Trio", 150, "Gano"
    elif es_doble_par(mano):
        return "Doble Par", 100, "Gano"
    elif es_par(mano):
        return "Par", 50, "Gano"
    elif es_carta_alta(mano):
        # La carta alta por defecto la tomamos como pérdida pequeña en este modelo
        return "Carta Alta", -20, "Perdio"

def jugar_partida(usuario_actual):
    """Coordina la lógica real de juego usando el mazo físico y la evaluación."""
    print(f"\n--- NUEVA PARTIDA DE POKER PARA: {usuario_actual['username'].upper()} ---")
    input("Presiona [ENTER] para barajar el mazo y repartir...")
    
    # 1. Crear y preparar mazo dinámico
    mazo_juego = mazo.crear_mazo()
    mazo.barajar_mazo(mazo_juego)
    
    # 2. Repartir 5 cartas reales
    mano_jugador = mazo.repartir_mano(mazo_juego, cantidad=5)
    
    # 3. Mostrar cartas en pantalla
    mostrar_cartas(mano_jugador)
    
    # 4. Procesar matemáticamente la combinación de la mano
    combinacion, puntos, resultado = evaluar_mano(mano_jugador)
    
    print(f"\nResultado Evaluado: ¡{combinacion.upper()}!")
    print(f"Puntos calculados: {puntos} | Condición: {resultado}")
    
    # Convertir la mano a la estructura compacta "A♠ K♥ ..." para guardarla en una celda CSV
    mano_texto = mazo.mano_a_texto(mano_jugador)
    fecha_actual = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    
    # 5. Persistir el resultado al CSV a través de database.py
    database.guardar_resultado_poker(
        fecha=fecha_actual,
        username=usuario_actual['username'],
        puntos_ganados=puntos,
        mano_final=mano_texto,
        resultado=resultado
    )
    print("-> El resultado de la partida ha sido guardado exitosamente.")