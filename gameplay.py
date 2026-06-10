# =============================================================================
# gameplay.py - Motor de juego y evaluación analítica (Estructuras Tradicionales)
# =============================================================================
from datetime import datetime
import mazo
import database

def mostrar_cartas(mano):
    print("\nCartas del jugador:")
    for i in range(len(mano)):
        print(mano[i]["valor"], "de", mano[i]["palo"])


def contar_valores(mano):
    valores = {}
    for carta in mano:
        valor = carta["valor"]
        if valor in valores:
            valores[valor] += 1
        else:
            valores[valor] = 1
    return valores


def es_par(mano):
    valores = contar_valores(mano)
    for valor in valores:
        if valores[valor] == 2:
            return True
    return False


def es_doble_par(mano):
    valores = contar_valores(mano)
    contador = 0
    for valor in valores:
        if valores[valor] == 2:
            contador += 1
            
    if contador == 2:
        return True
    return False


def es_trio(mano):
    valores = contar_valores(mano)
    for valor in valores:
        if valores[valor] == 3:
            return True
    return False


def es_poker(mano):
    valores = contar_valores(mano)
    for valor in valores:
        if valores[valor] == 4:
            return True
    return False


def es_color(mano):
    # Guardamos el palo de la primera carta para comparar los demás
    palo_inicial = mano[0]["palo"]
    for carta in mano:
        if carta["palo"] != palo_inicial:
            return False
    return True


def es_full_house(mano):
    valores = contar_valores(mano)
    tiene_par = False
    tiene_trio = False

    for valor in valores:
        if valores[valor] == 2:
            tiene_par = True
        if valores[valor] == 3:
            tiene_trio = True

    if tiene_par and tiene_trio:
        return True
    return False


def es_escalera(mano):
    # Traducimos los valores de texto a números usando el diccionario de mazo
    numeros = []
    for carta in mano:
        numeros.append(mazo.VALOR_NUMERICO[carta["valor"]])

    # Algoritmo de ordenamiento de burbuja clásico (tal cual tu plantilla)
    for i in range(len(numeros)):
        for j in range(i + 1, len(numeros)):
            if numeros[i] > numeros[j]:
                auxiliar = numeros[i]
                numeros[i] = numeros[j]
                numeros[j] = auxiliar

    # Comprobamos si las 5 cartas ordenadas son consecutivas una a una
    if (numeros[1] == numeros[0] + 1 and 
        numeros[2] == numeros[1] + 1 and 
        numeros[3] == numeros[2] + 1 and 
        numeros[4] == numeros[3] + 1):
        return True
    return False


def es_carta_alta(mano):
    # Evalúa que no se cumpla ninguna de las combinaciones superiores
    if (not es_par(mano) and 
        not es_doble_par(mano) and 
        not es_trio(mano) and 
        not es_escalera(mano) and 
        not es_color(mano) and 
        not es_full_house(mano) and 
        not es_poker(mano)):
        return True
    return False


def evaluar_mano(mano):
    """Evalúa la mano jerárquicamente y define la recompensa en puntos"""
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
        return "Carta Alta", -20, "Perdio"


def jugar_partida(usuario_actual):
    """Coordina la partida de Poker utilizando el mazo y guardando el resultado"""
    print(f"\n--- NUEVA PARTIDA DE POKER PARA: {usuario_actual['username'].upper()} ---")
    input("Presiona [ENTER] para barajar el mazo y repartir...")
    
    # 1. Instanciar y barajar mazo del módulo mazo.py
    mazo_juego = mazo.crear_mazo()
    mazo.barajar_mazo(mazo_juego)
    
    # 2. Tomar las 5 cartas superiores
    mano_jugador = mazo.repartir_mano(mazo_juego, cantidad=5)
    
    # 3. Mostrar las cartas obtenidas usando la función clásica
    mostrar_cartas(mano_jugador)
    
    # 4. Obtener la combinación matemática analizando la lista de diccionarios
    combinacion, puntos, resultado = evaluar_mano(mano_jugador)
    
    print(f"\nResultado Evaluado: ¡{combinacion.upper()}!")
    print(f"Puntos calculados: {puntos} | Condición: {resultado}")
    
    # 5. Guardar la información en el CSV con formato amigable
    mano_texto = mazo.mano_a_texto(mano_jugador)
    fecha_actual = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    
    database.guardar_resultado_poker(
        fecha=fecha_actual,
        username=usuario_actual['username'],
        puntos_ganados=puntos,
        mano_final=mano_texto,
        resultado=resultado
    )
    print("-> El resultado de la partida ha sido guardado exitosamente.")