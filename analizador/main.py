from colorama import init, Fore, Style
from lexer import analizar

init()  # Necesario para que los colores funcionen en Windows

# ------------------------------------------------------------
# SECCIÓN 5: COLORES POR TIPO DE TOKEN
# ------------------------------------------------------------

COLORES = {
    "PALABRA_RESERVADA": Fore.CYAN,
    "IDENTIFICADOR":     Fore.GREEN,
    "NUMERO":            Fore.YELLOW,
    "OP_LOGICO":         Fore.MAGENTA,
    "OP_ARITMETICO":     Fore.BLUE,
    "ERROR":             Fore.RED,
}

# ------------------------------------------------------------
# SECCIÓN 6: FUNCIONES DE IMPRESIÓN
# ------------------------------------------------------------

def imprimir_tabla(tokens):
    """Imprime cada token en forma de tabla con su tipo."""
    print("\n" + "=" * 50)
    print("  TABLA DE TOKENS")
    print("=" * 50)
    print(f"  {'LEXEMA':<15} {'TIPO'}")
    print("-" * 50)

    for lexema, tipo in tokens:
        color = COLORES.get(tipo, Fore.WHITE)
        print(f"  {color}{lexema:<15}{Style.RESET_ALL} {tipo}")

    print("=" * 50)


def imprimir_codigo_coloreado(tokens):
    """Imprime el código fuente con cada token en su color."""
    print("\nCÓDIGO FUENTE ANALIZADO:")
    print("-" * 50)

    for lexema, tipo in tokens:
        color = COLORES.get(tipo, Fore.WHITE)
        print(color + lexema + Style.RESET_ALL, end=" ")

    print("\n" + "-" * 50)


def imprimir_leyenda():
    """Imprime la leyenda de colores."""
    print("\nLEYENDA:")
    for tipo, color in COLORES.items():
        print(f"  {color}■{Style.RESET_ALL} {tipo}")


def imprimir_resumen(tokens):
    """Imprime cuántos tokens de cada tipo se encontraron."""
    conteo = {}
    for _, tipo in tokens:
        conteo[tipo] = conteo.get(tipo, 0) + 1

    print("\nRESUMEN:")
    print("-" * 50)
    for tipo, cantidad in conteo.items():
        color = COLORES.get(tipo, Fore.WHITE)
        print(f"  {color}{tipo:<20}{Style.RESET_ALL} {cantidad} token(s)")


# ------------------------------------------------------------
# SECCIÓN 7: PUNTO DE ENTRADA
# ------------------------------------------------------------

def main():
    nombre_archivo = "codigo_fuente.txt"

    try:
        with open(nombre_archivo, "r", encoding="utf-8") as f:
            texto = f.read()
    except FileNotFoundError:
        print(f"{Fore.RED}Error: No se encontró '{nombre_archivo}'{Style.RESET_ALL}")
        print("Asegúrate de que el archivo esté en la misma carpeta que main.py")
        return

    print(f"\nArchivo: {nombre_archivo}")
    print(f"Contenido original:\n{texto}")

    tokens = analizar(texto)

    imprimir_codigo_coloreado(tokens)
    imprimir_tabla(tokens)
    imprimir_resumen(tokens)
    imprimir_leyenda()


if __name__ == "__main__":
    main()