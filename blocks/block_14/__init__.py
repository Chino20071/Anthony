from core.pantalla import limpiar_pantalla, gotoxy, Frame


def decorador_inicio(funcion):
    def wrapper(*args, **kwargs):
        print("Iniciando ejecucion de proceso...")
        return funcion(*args, **kwargs)
    return wrapper


def decorador_positivo(funcion):
    def wrapper(n):
        if n < 0:
            print("Error: El argumento de entrada es negativo.")
            return None
        return funcion(n)
    return wrapper


@decorador_inicio
def proceso_saludar(nombre):
    print(f"Hola de manera formal, {nombre}")


@decorador_positivo
def calcular_cuadrado(n):
    return n ** 2


def multiplicar(a, b, c):
    """Funcion que multiplica tres numeros"""
    return a * b * c


def vista_ejercicio_1():
    limpiar_pantalla()
    frame = Frame(2, 2, 92, 20, "\033[1;32m", centered=True)
    frame.draw()
    left = frame.start_col + 3

    gotoxy(left, 4)
    print("\033[1;32m=== BLOQUE 14 - EJERCICIO 1: DESEMPAQUETADO BASICO ===\033[0m")

    gotoxy(left, 6)
    print("Tupla original:")
    tupla = (10, 20, 30, 40)
    gotoxy(left + 2, 7)
    print(f"valores = {tupla}")

    gotoxy(left, 9)
    print("Desempaquetado con *mitad:")
    gotoxy(left + 2, 10)
    print("primera, *mitad, ultima = valores")

    primera, *mitad, ultima = tupla

    gotoxy(left, 12)
    print("=== RESULTADOS ===")
    gotoxy(left + 2, 13)
    print(f"primera = {primera}")
    gotoxy(left + 2, 14)
    print(f"mitad = {mitad}")
    gotoxy(left + 2, 15)
    print(f"ultima = {ultima}")

    gotoxy(left, 17)
    print("Explicacion: *mitad captura todos los elementos del medio como lista")

    input("\nPresione Enter para continuar...")


def vista_ejercicio_2():
    limpiar_pantalla()
    frame = Frame(2, 2, 92, 20, "\033[1;32m", centered=True)
    frame.draw()
    left = frame.start_col + 3

    gotoxy(left, 4)
    print("\033[1;32m=== BLOQUE 14 - EJERCICIO 2: DESEMPAQUETADO EN FUNCIONES ===\033[0m")

    gotoxy(left, 6)
    print("Definicion de la funcion:")
    gotoxy(left + 2, 7)
    print("def multiplicar(a, b, c):")
    gotoxy(left + 4, 8)
    print("return a * b * c")

    gotoxy(left, 10)
    print("Lista de argumentos:")
    lista_numeros = [2, 3, 4]
    gotoxy(left + 2, 11)
    print(f"argumentos = {lista_numeros}")

    gotoxy(left, 13)
    print("=== LLAMADA CON DESEMPAQUETADO ===")
    gotoxy(left + 2, 14)
    print("multiplicar(*argumentos)  # equivale a multiplicar(2, 3, 4)")

    resultado = multiplicar(*lista_numeros)

    gotoxy(left, 16)
    print("=== RESULTADO ===")
    gotoxy(left + 2, 17)
    print(f"multiplicar(2, 3, 4) = 2 * 3 * 4 = {resultado}")

    gotoxy(left, 19)
    print("Explicacion: El operador * desempaqueta la lista en argumentos individuales")

    input("\nPresione Enter para continuar...")


def vista_ejercicio_3():
    limpiar_pantalla()
    frame = Frame(2, 2, 92, 22, "\033[1;32m", centered=True)
    frame.draw()
    left = frame.start_col + 3

    gotoxy(left, 4)
    print("\033[1;32m=== BLOQUE 14 - EJERCICIO 3: COMBINACION DE DICCIONARIOS ===\033[0m")

    gotoxy(left, 6)
    print("Diccionarios originales:")
    dict1 = {"a": 1, "b": 2}
    dict2 = {"c": 3, "d": 4}
    gotoxy(left + 2, 7)
    print(f"dict1 = {dict1}")
    gotoxy(left + 2, 8)
    print(f"dict2 = {dict2}")

    gotoxy(left, 10)
    print("=== COMBINACION CON ** ===")
    gotoxy(left + 2, 11)
    print("combinado = {**dict1, **dict2}")

    combinado = {**dict1, **dict2}

    gotoxy(left, 13)
    print("=== RESULTADO ===")
    gotoxy(left + 2, 14)
    print(f"combinado = {combinado}")

    gotoxy(left, 16)
    print("=== VERIFICACION DE ORIGINALES ===")
    gotoxy(left + 2, 17)
    print(f"dict1 original = {dict1} (no fue modificado)")
    gotoxy(left + 2, 18)
    print(f"dict2 original = {dict2} (no fue modificado)")

    gotoxy(left, 20)
    print("Explicacion: ** desempaqueta los pares clave-valor del diccionario")
    gotoxy(left + 2, 21)
    print("Se crea un NUEVO diccionario sin modificar los originales")

    input("\nPresione Enter para continuar...")