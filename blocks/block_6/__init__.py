from core.pantalla import limpiar_pantalla, gotoxy, Frame
import main


def vista_ejercicio_1():
    limpiar_pantalla()
    frame = Frame(2, 2, 85, 18, "\033[1;32m", centered=True)
    frame.draw()
    left = frame.start_col + 3

    gotoxy(left, 4)
    print("\033[1;32m=== BLOQUE 6 - EJERCICIO 1: NUMEROS DEL 1 AL 10 ===\033[0m")

    gotoxy(left, 6)
    print("Uso del bucle while para mostrar numeros del 1 al 10:")

    contador = 1
    fila = 8
    while contador <= 10:
        gotoxy(left, fila)
        print(f"Numero: {contador}")
        contador += 1
        fila += 1

    gotoxy(left, 19)
    print("Explicacion: while repite mientras la condicion contador <= 10 sea verdadera")

    input("\nPresione Enter para continuar...")


def vista_ejercicio_2():
    limpiar_pantalla()
    frame = Frame(2, 2, 85, 16, "\033[1;32m", centered=True)
    frame.draw()
    left = frame.start_col + 3

    gotoxy(left, 4)
    print("\033[1;32m=== BLOQUE 6 - EJERCICIO 2: RECORRIDO CON ENUMERATE ===\033[0m")

    frutas = ["manzana", "pera", "uva"]

    gotoxy(left, 6)
    print("Lista original de frutas:")
    gotoxy(left + 2, 7)
    print(frutas)

    gotoxy(left, 9)
    print("Recorrido con enumerate() (indice, valor):")

    for indice, fruta in enumerate(frutas):
        gotoxy(left + 2, 11 + indice)
        print(f"Indice {indice}: {fruta}")

    gotoxy(left, 15)
    print("Nota: enumerate() devuelve pares (indice, elemento) para recorrer colecciones")

    input("\nPresione Enter para continuar...")


def vista_ejercicio_3():
    limpiar_pantalla()
    frame = Frame(2, 2, 85, 18, "\033[1;32m", centered=True)
    frame.draw()
    left = frame.start_col + 3

    gotoxy(left, 4)
    print("\033[1;32m=== BLOQUE 6 - EJERCICIO 3: LIST COMPREHENSION ===\033[0m")

    gotoxy(left, 6)
    print("Sintaxis de List Comprehension: [x**2 for x in range(1, 11) if x % 2 == 0]")
    gotoxy(left, 7)
    print("Significado: Para cada x del 1 al 10, si x es par, guarda x al cuadrado")

    cuadrados_pares = [x ** 2 for x in range(1, 11) if x % 2 == 0]

    gotoxy(left, 9)
    print("Cuadrados de numeros pares del 1 al 10:")
    gotoxy(left + 2, 10)
    print("Numeros pares: 2, 4, 6, 8, 10")

    for idx, valor in enumerate(cuadrados_pares):
        gotoxy(left + 2, 12 + idx)
        print(f"{2 * (idx + 1)} al cuadrado = {valor}")

    gotoxy(left, 18)
    print(f"Resultado final: {cuadrados_pares}")

    input("\nPresione Enter para continuar...")