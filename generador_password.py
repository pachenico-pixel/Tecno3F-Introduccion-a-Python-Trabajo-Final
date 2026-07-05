"""
GENERADOR DE CONTRASEÑAS
------------------------
Permite generar una contraseña aleatoria segun los criterios elegidos
por el usuario (longitud, mayusculas, minusculas, numeros, simbolos).
"""

import random
import string


def pedir_entero(mensaje, minimo, maximo):
    """Pide un numero entero dentro de un rango, validando la entrada."""
    while True:
        entrada = input(mensaje).strip()
        if entrada.isdigit() and minimo <= int(entrada) <= maximo:
            return int(entrada)
        print(f"Debe ingresar un numero entre {minimo} y {maximo}.")


def preguntar_si_no(mensaje):
    while True:
        respuesta = input(mensaje + " (s/n): ").strip().lower()
        if respuesta in ("s", "si"):
            return True
        if respuesta in ("n", "no"):
            return False
        print("Respuesta invalida. Ingrese 's' o 'n'.")


def generar_contrasena(longitud, usar_mayus, usar_minus, usar_numeros, usar_simbolos):
    caracteres = ""
    if usar_mayus:
        caracteres += string.ascii_uppercase
    if usar_minus:
        caracteres += string.ascii_lowercase
    if usar_numeros:
        caracteres += string.digits
    if usar_simbolos:
        caracteres += "!@#$%^&*()-_=+"

    if not caracteres:
        return None

    return "".join(random.choice(caracteres) for _ in range(longitud))


def main():
    print("#" * 40)
    print("   GENERADOR DE CONTRASEÑAS")
    print("#" * 40)

    while True:
        longitud = pedir_entero("\nLongitud de la contraseña (4-64): ", 4, 64)
        usar_mayus = preguntar_si_no("¿Incluir mayusculas?")
        usar_minus = preguntar_si_no("¿Incluir minusculas?")
        usar_numeros = preguntar_si_no("¿Incluir numeros?")
        usar_simbolos = preguntar_si_no("¿Incluir simbolos (!@#$...)?")

        contrasena = generar_contrasena(
            longitud, usar_mayus, usar_minus, usar_numeros, usar_simbolos
        )

        if contrasena is None:
            print("\nDebe seleccionar al menos un tipo de caracter.")
        else:
            print("\n" + "=" * 40)
            print(f"Contraseña generada: {contrasena}")
            print("=" * 40)

        if not preguntar_si_no("\n¿Desea generar otra contraseña?"):
            print("\n¡Hasta luego!")
            break


if __name__ == "__main__":
    main()
