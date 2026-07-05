"""
TA-TE-TI: USUARIO VS USUARIO
-----------------------------
Juego de tres en linea para dos jugadores humanos, por terminal.
"""

tablero = [" " for _ in range(9)]

COMBINACIONES_GANADORAS = [
    (0, 1, 2), (3, 4, 5), (6, 7, 8),  # filas
    (0, 3, 6), (1, 4, 7), (2, 5, 8),  # columnas
    (0, 4, 8), (2, 4, 6),             # diagonales
]


def mostrar_tablero():
    print()
    for fila in range(3):
        i = fila * 3
        print(f" {tablero[i]} | {tablero[i+1]} | {tablero[i+2]} ")
        if fila < 2:
            print("---+---+---")
    print()


def hay_ganador(jugador):
    return any(all(tablero[pos] == jugador for pos in comb) for comb in COMBINACIONES_GANADORAS)


def tablero_lleno():
    return " " not in tablero


def pedir_posicion(jugador):
    while True:
        entrada = input(f"Jugador {jugador}, elija una casilla (1-9): ").strip()
        if entrada.isdigit() and 1 <= int(entrada) <= 9:
            pos = int(entrada) - 1
            if tablero[pos] == " ":
                return pos
            print("Esa casilla ya esta ocupada. Elija otra.")
        else:
            print("Entrada invalida. Ingrese un numero del 1 al 9.")


def preguntar_si_no(mensaje):
    while True:
        respuesta = input(mensaje + " (s/n): ").strip().lower()
        if respuesta in ("s", "si"):
            return True
        if respuesta in ("n", "no"):
            return False
        print("Respuesta invalida. Ingrese 's' o 'n'.")


def jugar_partida():
    global tablero
    tablero = [" " for _ in range(9)]
    jugador_actual = "X"

    print("\nReferencia de casillas:")
    print(" 1 | 2 | 3 ")
    print("---+---+---")
    print(" 4 | 5 | 6 ")
    print("---+---+---")
    print(" 7 | 8 | 9 ")

    mostrar_tablero()

    while True:
        pos = pedir_posicion(jugador_actual)
        tablero[pos] = jugador_actual
        mostrar_tablero()

        if hay_ganador(jugador_actual):
            print(f"¡Felicitaciones! El jugador {jugador_actual} gano la partida.")
            break

        if tablero_lleno():
            print("¡Empate! El tablero se lleno sin un ganador.")
            break

        jugador_actual = "O" if jugador_actual == "X" else "X"


def main():
    print("#" * 40)
    print("   TA-TE-TI: USUARIO VS USUARIO")
    print("#" * 40)

    while True:
        jugar_partida()
        if not preguntar_si_no("\n¿Desean jugar otra partida?"):
            print("\n¡Hasta luego!")
            break


if __name__ == "__main__":
    main()
