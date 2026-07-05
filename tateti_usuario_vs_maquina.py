"""
TA-TE-TI: USUARIO VS MAQUINA
------------------------------
Juego de tres en linea, el usuario ("X") juega contra la maquina ("O").
La maquina intenta ganar, si no puede bloquea al usuario, y si no
elige una casilla libre al azar.
"""

import random

tablero = [" " for _ in range(9)]

COMBINACIONES_GANADORAS = [
    (0, 1, 2), (3, 4, 5), (6, 7, 8),
    (0, 3, 6), (1, 4, 7), (2, 5, 8),
    (0, 4, 8), (2, 4, 6),
]

JUGADOR = "X"
MAQUINA = "O"


def mostrar_tablero():
    print()
    for fila in range(3):
        i = fila * 3
        print(f" {tablero[i]} | {tablero[i+1]} | {tablero[i+2]} ")
        if fila < 2:
            print("---+---+---")
    print()


def hay_ganador(simbolo):
    return any(all(tablero[pos] == simbolo for pos in comb) for comb in COMBINACIONES_GANADORAS)


def tablero_lleno():
    return " " not in tablero


def casillas_libres():
    return [i for i, valor in enumerate(tablero) if valor == " "]


def pedir_posicion():
    while True:
        entrada = input("Elija una casilla (1-9): ").strip()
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


def encontrar_jugada_ganadora(simbolo):
    """Busca una casilla libre que, jugada por 'simbolo', gane la partida."""
    for pos in casillas_libres():
        tablero[pos] = simbolo
        gana = hay_ganador(simbolo)
        tablero[pos] = " "
        if gana:
            return pos
    return None


def jugada_maquina():
    # 1) Si la maquina puede ganar, gana.
    pos = encontrar_jugada_ganadora(MAQUINA)
    if pos is not None:
        return pos

    # 2) Si el jugador puede ganar en su proximo turno, lo bloquea.
    pos = encontrar_jugada_ganadora(JUGADOR)
    if pos is not None:
        return pos

    # 3) Prefiere el centro si esta libre.
    if tablero[4] == " ":
        return 4

    # 4) Elige una casilla libre al azar.
    return random.choice(casillas_libres())


def jugar_partida():
    global tablero
    tablero = [" " for _ in range(9)]

    print("\nReferencia de casillas:")
    print(" 1 | 2 | 3 ")
    print("---+---+---")
    print(" 4 | 5 | 6 ")
    print("---+---+---")
    print(" 7 | 8 | 9 ")
    print("\nUsted juega con 'X', la maquina juega con 'O'.")

    mostrar_tablero()

    while True:
        # Turno del usuario
        pos = pedir_posicion()
        tablero[pos] = JUGADOR
        mostrar_tablero()

        if hay_ganador(JUGADOR):
            print("¡Felicitaciones! Usted gano la partida.")
            break
        if tablero_lleno():
            print("¡Empate! El tablero se lleno sin un ganador.")
            break

        # Turno de la maquina
        print("Turno de la maquina...")
        pos = jugada_maquina()
        tablero[pos] = MAQUINA
        mostrar_tablero()

        if hay_ganador(MAQUINA):
            print("La maquina gano la partida. ¡Suerte para la proxima!")
            break
        if tablero_lleno():
            print("¡Empate! El tablero se lleno sin un ganador.")
            break


def main():
    print("#" * 40)
    print("   TA-TE-TI: USUARIO VS MAQUINA")
    print("#" * 40)

    while True:
        jugar_partida()
        if not preguntar_si_no("\n¿Desea jugar otra partida?"):
            print("\n¡Hasta luego!")
            break


if __name__ == "__main__":
    main()
