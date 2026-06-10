# =============================================================================
# mazo.py - Módulo para crear, barajar y repartir cartas del mazo
# Maneja el mazo de 52 cartas estándar
# =============================================================================
import random # Para barajar el mazo

# Listas de palos y valores de las cartas
PALOS = ["♠", "♥", "♦", "♣"]
VALORES = ["2", "3", "4", "5", "6", "7", "8", "9", "10", "J", "Q", "K", "A"]

# Diccionario de valores numéricos para comparación
VALOR_NUMERICO = {
    "2": 2, "3": 3, "4": 4, "5": 5, "6": 6, "7": 7, "8": 8, "9": 9, "10": 10,
    "J": 11, "Q": 12, "K": 13, "A": 14
}

def crear_mazo():
    """
    Crea un mazo estándar de 52 cartas como lista de diccionarios.
    Retorna:
        list: Lista de 52 cartas, cada una como diccionario {valor, palo}.
    """
    # Lista acumuladora del mazo
    mazo = []

    # Doble bucle para combinar todos los palos y valores
    for palo in PALOS:
        for valor in VALORES:
            # Cada carta es un diccionario con valor y palo
            mazo.append({"valor": valor, "palo": palo})
    return mazo # Retornar los 52 diccionarios

def barajar_mazo(mazo):
    """
    Baraja el mazo usando el módulo random (mezcla aleatoria).
    Parámetro:
        mazo (list): El mazo de cartas a barajar.
    Retorna:
        list: El mismo mazo pero con orden aleatorio.
    """
    # random.shuffle modifica la lista en su lugar
    random.shuffle(mazo)
    return mazo

def repartir_mano(mazo, cantidad=5):
    """
    Reparte una cantidad de cartas del tope del mazo.
    Parámetro:
        mazo (list): El mazo del que se reparten cartas.
        cantidad (int): Número de cartas a repartir (por defecto 5).
    Retorna:
        list: Lista de cartas repartidas.
    """
    # Lista acumuladora de la mano
    mano = []
    # Contador de cartas repartidas
    repartidas = 0
    
    # Repartir cartas tomando del inicio del mazo
    while repartidas < cantidad and len(mazo) > 0:
        # pop(0) quita el primer elemento de la lista
        mano.append(mazo.pop(0))
        repartidas += 1 # Incrementar contador
    return mano

def carta_a_texto(carta):
    """
    Convierte una carta (diccionario) a su representación en texto.
    Parámetro:
        carta (dict): Diccionario con 'valor' y 'palo'.
    Retorna:
        str: Texto de la carta, ej: "A♠", "10♥".
    """
    return f"{carta['valor']}{carta['palo']}"

def mano_a_texto(mano):
    """
    Convierte una mano (lista de cartas) a texto legible.
    Parámetro:
        mano (list): Lista de diccionarios de cartas.
    Retorna:
        str: Cartas separadas por espacios, ej: "A♠ K♥ Q♦ J♣ 10♠".
    """
    textos = [carta_a_texto(carta) for carta in mano]
    return "  ".join(textos)
