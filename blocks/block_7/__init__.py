from core.pantalla import limpiar_pantalla, gotoxy, Frame
import main


def calcular_doble(numero: float) -> float:
    """Funcion que calcula el doble de un numero"""
    return numero * 2


def sumar_argumentos(*args) -> float:
    """Funcion que suma todos los argumentos recibidos usando *args"""
    return sum(args)


def calcular_factorial(n: int) -> int:
    """Funcion recursiva que calcula el factorial de un numero"""
    if n == 0 or n == 1:
        return 1
    return n * calcular_factorial(n - 1)


def vista_ejercicio_1():
    limpiar_pantalla()
    frame = Frame(2, 2, 85, 18, "\033[1;32m", centered=True)
    frame.draw()
    left = frame.start_col + 3

    gotoxy(left, 4)
    print("\033[1;32m=== BLOQUE 7 - EJERCICIO 1: CALCULO DE ENTRADA DUPLICADA ===\033[0m")

    gotoxy(left, 6)
    print("Definicion de la funcion: calcular_doble(numero) -> return numero * 2")

    numero = main.app_instance.input_integer_quality(
        "Ingrese cualquier numero", -999999, 999999, x=left, y=8
    )

    resultado = calcular_doble(numero)

    gotoxy(left, 11)
    print(f"Operacion realizada: {numero} * 2")
    gotoxy(left, 12)
    print(f"El doble calculado mediante la funcion es: {resultado}")

    gotoxy(left, 14)
    print("Nota: La funcion recibe un parametro y retorna el valor multiplicado por 2")

    input("\nPresione Enter para continuar...")


def vista_ejercicio_2():
    limpiar_pantalla()
    frame = Frame(2, 2, 85, 20, "\033[1;32m", centered=True)
    frame.draw()
    left = frame.start_col + 3

    gotoxy(left, 4)
    print("\033[1;32m=== BLOQUE 7 - EJERCICIO 2: AGREGACION POR EMPAQUETADO (*args) ===\033[0m")

    gotoxy(left, 6)
    print("Definicion de la funcion: sumar_argumentos(*args) -> return sum(args)")
    gotoxy(left, 7)
    print("El *args permite recibir cualquier cantidad de argumentos posicionales")

    valores = (5, 10, 15, 20)

    gotoxy(left, 9)
    print("=== PROCESO ===")
    gotoxy(left + 2, 10)
    print(f"Tupla original: {valores}")
    gotoxy(left + 2, 11)
    print("Desempaquetado en la funcion: sumar_argumentos(*valores)")
    gotoxy(left + 2, 12)
    print("El *valores desempaqueta la tupla en argumentos individuales: 5, 10, 15, 20")

    resultado = sumar_argumentos(*valores)

    gotoxy(left, 14)
    print("=== RESULTADO ===")
    gotoxy(left + 2, 15)
    print(f"Suma de los elementos: 5 + 10 + 15 + 20 = {resultado}")

    gotoxy(left, 17)
    print("Nota: *args empaqueta los argumentos en una tupla dentro de la funcion")

    input("\nPresione Enter para continuar...")


def vista_ejercicio_3():
    limpiar_pantalla()
    frame = Frame(2, 2, 85, 22, "\033[1;32m", centered=True)
    frame.draw()
    left = frame.start_col + 3

    gotoxy(left, 4)
    print("\033[1;32m=== BLOQUE 7 - EJERCICIO 3: RECURSIVIDAD DEL FACTORIAL ===\033[0m")

    gotoxy(left, 6)
    print("Definicion de la funcion recursiva:")
    gotoxy(left + 2, 7)
    print("def calcular_factorial(n):")
    gotoxy(left + 4, 8)
    print("if n == 0 or n == 1: return 1  # caso base")
    gotoxy(left + 4, 9)
    print("return n * calcular_factorial(n - 1)  # llamada recursiva")

    n = 5

    gotoxy(left, 11)
    print("=== PROCESO DE CALCULO PARA n = 5 ===")
    gotoxy(left + 2, 12)
    print("5! = 5 * 4 * 3 * 2 * 1")
    gotoxy(left + 2, 13)
    print("Paso 1: 5 * factorial(4)")
    gotoxy(left + 2, 14)
    print("Paso 2: 5 * (4 * factorial(3))")
    gotoxy(left + 2, 15)
    print("Paso 3: 5 * (4 * (3 * factorial(2)))")
    gotoxy(left + 2, 16)
    print("Paso 4: 5 * (4 * (3 * (2 * factorial(1))))")
    gotoxy(left + 2, 17)
    print("Paso 5: 5 * (4 * (3 * (2 * 1))) = 120")

    resultado = calcular_factorial(n)

    gotoxy(left, 19)
    print("=== RESULTADO ===")
    gotoxy(left + 2, 20)
    print(f"El factorial de {n}! es igual a: {resultado}")

    input("\nPresione Enter para continuar...")