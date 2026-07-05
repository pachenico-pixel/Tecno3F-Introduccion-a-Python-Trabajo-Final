"""
MODULO DE TICKETS
------------------
Permite dar de alta tickets, leerlos por numero y salir del programa.
"""

import random

# Diccionario donde se almacenan los tickets en memoria.
# Clave: numero de ticket (int) | Valor: dict con los datos del ticket
tickets = {}


def generar_numero_ticket():
    """Genera un numero de ticket random entre 1000 y 9999, evitando repetidos."""
    numero = random.randint(1000, 9999)
    while numero in tickets:
        numero = random.randint(1000, 9999)
    return numero


def mostrar_ticket(numero, datos):
    """Imprime por pantalla la informacion de un ticket."""
    print("\n" + "=" * 40)
    print(f"TICKET N° {numero}")
    print("=" * 40)
    print(f"Nombre    : {datos['nombre']}")
    print(f"Sector    : {datos['sector']}")
    print(f"Asunto    : {datos['asunto']}")
    print(f"Problema  : {datos['problema']}")
    print("=" * 40)


def preguntar_si_no(mensaje):
    """Pide una respuesta s/n hasta que sea valida. Devuelve True para 's', False para 'n'."""
    while True:
        respuesta = input(mensaje + " (s/n): ").strip().lower()
        if respuesta in ("s", "si"):
            return True
        if respuesta in ("n", "no"):
            return False
        print("Respuesta invalida. Por favor ingrese 's' o 'n'.")


def alta_ticket():
    """Flujo de alta de un nuevo ticket. Se repite mientras el usuario quiera cargar otro."""
    while True:
        print("\n--- ALTA DE TICKET ---")
        nombre = input("Nombre: ").strip()
        sector = input("Sector: ").strip()
        asunto = input("Asunto: ").strip()
        problema = input("Descripcion del problema: ").strip()

        numero = generar_numero_ticket()
        datos = {
            "nombre": nombre,
            "sector": sector,
            "asunto": asunto,
            "problema": problema,
        }
        tickets[numero] = datos

        mostrar_ticket(numero, datos)
        print(f"\n*** IMPORTANTE: recuerde su numero de ticket ({numero}) para futuras consultas ***")

        if not preguntar_si_no("\n¿Desea cargar otro ticket?"):
            break  # vuelve al menu principal


def leer_ticket():
    """Flujo de lectura de un ticket por numero. Se repite mientras el usuario quiera leer otro."""
    while True:
        print("\n--- LECTURA DE TICKET ---")
        entrada = input("Ingrese el numero de ticket: ").strip()

        if not entrada.isdigit():
            print("Numero invalido. Debe ingresar solo digitos.")
        else:
            numero = int(entrada)
            if numero in tickets:
                mostrar_ticket(numero, tickets[numero])
            else:
                print(f"No se encontro ningun ticket con el numero {numero}.")

        if not preguntar_si_no("\n¿Desea leer otro ticket?"):
            break  # vuelve al menu principal


def salir():
    """Pide confirmacion antes de cerrar el programa. Devuelve True si hay que salir."""
    return preguntar_si_no("¿Esta seguro que desea salir del programa?")


def menu_principal():
    while True:
        print("\n" + "#" * 40)
        print("   SISTEMA DE GESTION DE TICKETS")
        print("#" * 40)
        print("1) Alta de ticket")
        print("2) Leer ticket")
        print("3) Salir")

        opcion = input("Seleccione una opcion: ").strip()

        if opcion == "1":
            alta_ticket()
        elif opcion == "2":
            leer_ticket()
        elif opcion == "3":
            if salir():
                print("\nSaliendo del programa. ¡Hasta luego!")
                break
            # si no confirma, vuelve al menu principal
        else:
            print("Opcion invalida. Intente nuevamente.")


if __name__ == "__main__":
    menu_principal()
