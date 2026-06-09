# =============================================================================
# mazo.py - Módulo para crear, barajar y repartir cartas del mazo
# =============================================================================
import random

PALOS = ["♠", "♥", "♦", "♣"]
VALORES = ["2", "3", "4", "5", "6", "7", "8", "9", "10", "J", "Q", "K", "A"]

VALOR_NUMERICO = {
    "2": 2, "3": 3, "4": 4, "5": 5, "6": 6, "7": 7, "8": 8, "9": 9, "10": 10,
    "J": 11, "Q": 12, "K": 13, "A": 14
}

def crear_mazo():
    mazo = []
    for palo in PALOS:
        for valor in VALORES:
            mazo.append({"valor": valor, "palo": palo})
    return mazo

def barajar_mazo(mazo):
    random.shuffle(mazo)
    return mazo

def repartir_mano(mazo, cantidad=5):
    mano = []
    repartidas = 0
    while repartidas < cantidad and len(mazo) > 0:
        mano.append(mazo.pop(0))
        repartidas += 1
    return mano

def carta_a_texto(carta):
    return f"{carta['valor']}{carta['palo']}"

def mano_a_texto(mano):
    textos = [carta_a_texto(carta) for carta in mano]
    return "  ".join(textos)