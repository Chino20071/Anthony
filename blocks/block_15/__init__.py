from core.pantalla import limpiar_pantalla, gotoxy, Frame
from functools import reduce


def vista_ejercicio_1():
    limpiar_pantalla()
    frame = Frame(2, 2, 92, 20, "\033[1;32m", centered=True)
    frame.draw()
    left = frame.start_col + 3

    gotoxy(left, 4)
    print("\033[1;32m=== BLOQUE 15 - EJERCICIO 1: MAP() CON LAMBDA ===\033[0m")

    gotoxy(left, 6)
    print("Que es map(): Aplica una funcion a cada elemento de una coleccion")
    gotoxy(left, 7)
    print("Sintaxis: map(lambda x: expresion, lista)")

    origen = [2, 4, 6]

    gotoxy(left, 9)
    print("=== PROCESO ===")
    gotoxy(left + 2, 10)
    print(f"Lista original: {origen}")
    gotoxy(left + 2, 11)
    print("Funcion aplicada: lambda x: x + 1")
    gotoxy(left + 2, 12)
    print("Proceso: 2+1=3, 4+1=5, 6+1=7")

    resultado = list(map(lambda x: x + 1, origen))

    gotoxy(left, 14)
    print("=== RESULTADO ===")
    gotoxy(left + 2, 15)
    print(f"Lista transformada: {resultado}")

    gotoxy(left, 17)
    print("Explicacion: map() devuelve un iterador, list() lo convierte en lista")

    input("\nPresione Enter para continuar...")


def vista_ejercicio_2():
    limpiar_pantalla()
    frame = Frame(2, 2, 92, 20, "\033[1;32m", centered=True)
    frame.draw()
    left = frame.start_col + 3

    gotoxy(left, 4)
    print("\033[1;32m=== BLOQUE 15 - EJERCICIO 2: FILTER() CON LAMBDA ===\033[0m")

    gotoxy(left, 6)
    print("Que es filter(): Filtra elementos segun una condicion (True/False)")
    gotoxy(left, 7)
    print("Sintaxis: filter(lambda x: condicion, lista)")

    origen = [1, 2, 3, 4, 5]

    gotoxy(left, 9)
    print("=== PROCESO ===")
    gotoxy(left + 2, 10)
    print(f"Lista original: {origen}")
    gotoxy(left + 2, 11)
    print("Condicion aplicada: lambda x: x > 3")
    gotoxy(left + 2, 12)
    print("Verificacion: 1>3? False, 2>3? False, 3>3? False, 4>3? True, 5>3? True")

    resultado = list(filter(lambda x: x > 3, origen))

    gotoxy(left, 14)
    print("=== RESULTADO ===")
    gotoxy(left + 2, 15)
    print(f"Elementos que cumplen x > 3: {resultado}")

    gotoxy(left, 17)
    print("Explicacion: filter() conserva solo los elementos que devuelven True")

    input("\nPresione Enter para continuar...")


def vista_ejercicio_3():
    limpiar_pantalla()
    frame = Frame(2, 2, 92, 24, "\033[1;32m", centered=True)
    frame.draw()
    left = frame.start_col + 3

    gotoxy(left, 4)
    print("\033[1;32m=== BLOQUE 15 - EJERCICIO 3: REDUCE() CON LAMBDA ===\033[0m")

    gotoxy(left, 6)
    print("Que es reduce(): Reduce una coleccion a un unico valor acumulado")
    gotoxy(left, 7)
    print("Sintaxis: reduce(lambda x, y: operacion, lista)")
    gotoxy(left, 8)
    print("Nota: reduce() viene del modulo functools")

    origen = [1, 2, 3, 4]

    gotoxy(left, 10)
    print("=== PROCESO PASO A PASO ===")
    gotoxy(left + 2, 11)
    print(f"Lista original: {origen}")
    gotoxy(left + 2, 12)
    print("Operacion: lambda x, y: x * y")
    gotoxy(left + 2, 13)
    print("Paso 1: x=1, y=2 -> 1 * 2 = 2")
    gotoxy(left + 2, 14)
    print("Paso 2: x=2, y=3 -> 2 * 3 = 6")
    gotoxy(left + 2, 15)
    print("Paso 3: x=6, y=4 -> 6 * 4 = 24")

    resultado = reduce(lambda x, y: x * y, origen)

    gotoxy(left, 17)
    print("=== RESULTADO ===")
    gotoxy(left + 2, 18)
    print(f"Producto acumulado: 1 * 2 * 3 * 4 = {resultado}")

    gotoxy(left, 20)
    print("Explicacion: reduce() acumula el resultado en cada iteracion")
    gotoxy(left + 2, 21)
    print("El primer argumento (x) es el acumulador")
    gotoxy(left + 2, 22)
    print("El segundo argumento (y) es el siguiente elemento")

    input("\nPresione Enter para continuar...")