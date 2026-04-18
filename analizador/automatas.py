AFD_RESERVADAS = {
    "transiciones": {
        0: {"s": 1, "p": 6},
        1: {"i": 2},
        2: {"n": 3},
        3: {"o": 4},
        4: {},
        6: {"a": 7},
        7: {"r": 8},
        8: {"a": 9},
        9: {},
    },
    "aceptacion": {2, 4, 9},
    "nombre": "PALABRA_RESERVADA"
}

AFD_IDENTIFICADOR = {
    "transiciones": {
        0: {"LETRA": 1},
        1: {"LETRA": 1, "DIGITO": 1},
    },
    "aceptacion": {1},
    "nombre": "IDENTIFICADOR"
}

AFD_NUMERO = {
    "transiciones": {
        0: {"DIGITO": 1},
        1: {"DIGITO": 1, ".": 2},
        2: {"DIGITO": 3},
        3: {"DIGITO": 3},
    },
    "aceptacion": {1, 3},
    "nombre": "NUMERO"
}

AFD_LOGICO = {
    "transiciones": {
        0: {"&": 1, "|": 3},
        1: {"&": 2},
        3: {"|": 4},
    },
    "aceptacion": {2, 4},
    "nombre": "OP_LOGICO"
}

AFD_ARITMETICO = {
    "transiciones": {
        0: {"+": 1, "-": 1, "*": 1, "/": 1},
    },
    "aceptacion": {1},
    "nombre": "OP_ARITMETICO"
}

# Lista de AFDs en orden de prioridad (RF4)
AFDS_EN_ORDEN = [
    AFD_RESERVADAS,
    AFD_IDENTIFICADOR,
    AFD_NUMERO,
    AFD_LOGICO,
    AFD_ARITMETICO,
]

# ------------------------------------------------------------
# SECCIÓN 2: SIMULADOR GENÉRICO
# ------------------------------------------------------------

def clasificar_simbolo(c):
    """Convierte un carácter en su categoría: LETRA, DIGITO, o el símbolo tal cual."""
    if c.isalpha():
        return "LETRA"
    if c.isdigit():
        return "DIGITO"
    return c


def simular_afd(afd, cadena):
    """
    Simula el AFD sobre la cadena dada.
    Retorna True si es aceptada, False si no.
    """
    estado = 0
    transiciones = afd["transiciones"]

    for caracter in cadena:
        simbolo = clasificar_simbolo(caracter)

        if estado not in transiciones:
            return False

        if simbolo in transiciones[estado]:
            estado = transiciones[estado][simbolo]
        else:
            return False

    return estado in afd["aceptacion"]