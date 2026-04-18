from automatas import AFDS_EN_ORDEN, simular_afd

# ------------------------------------------------------------
# SECCIÓN 3: CLASIFICADOR DE TOKENS
# Prueba cada AFD en orden de prioridad y retorna el tipo
# ------------------------------------------------------------

def clasificar_token(cadena):
    """
    Clasifica una cadena probando cada AFD en orden de prioridad.
    Retorna el nombre del token o 'ERROR' si ninguno acepta.
    """
    for afd in AFDS_EN_ORDEN:
        if simular_afd(afd, cadena):
            return afd["nombre"]
    return "ERROR"


# ------------------------------------------------------------
# SECCIÓN 4: ANALIZADOR LÉXICO
# Lee de izquierda a derecha tomando el token más largo (RF8)
# e ignora espacios y saltos de línea (RF7)
# ------------------------------------------------------------

def analizar(texto):
    """
    Recorre el texto y extrae tokens usando máxima coincidencia.
    Retorna una lista de tuplas: (lexema, tipo_token)
    """
    tokens = []
    i = 0

    while i < len(texto):
        # RF7: ignorar espacios y saltos de línea
        if texto[i] in (" ", "\n", "\t", "\r"):
            i += 1
            continue

        # RF8: buscar el token más largo válido
        mejor_lexema = None
        mejor_tipo = None

        for j in range(i + 1, len(texto) + 1):
            candidato = texto[i:j]
            tipo = clasificar_token(candidato)

            if tipo != "ERROR":
                mejor_lexema = candidato
                mejor_tipo = tipo

        if mejor_lexema:
            tokens.append((mejor_lexema, mejor_tipo))
            i += len(mejor_lexema)
        else:
            # Ningún autómata aceptó → error
            tokens.append((texto[i], "ERROR"))
            i += 1

    return tokens