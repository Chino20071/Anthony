from core.pantalla import limpiar_pantalla, gotoxy, Frame


def decorador_inicio(funcion):
    """Decorador que imprime un mensaje antes de ejecutar la funcion"""
    def wrapper(*args, **kwargs):
        print("Iniciando ejecucion de proceso...")
        return funcion(*args, **kwargs)
    return wrapper


def decorador_positivo(funcion):
    """Decorador que verifica que el argumento sea positivo antes de ejecutar"""
    def wrapper(n):
        if n < 0:
            print("Error: El argumento de entrada es negativo.")
            return None
        return funcion(n)
    return wrapper


@decorador_inicio
def proceso_saludar(nombre):
    """Funcion que saluda al usuario"""
    print(f"Hola de manera formal, {nombre}")


@decorador_positivo
def calcular_cuadrado(n):
    """Funcion que calcula el cuadrado de un numero"""
    return n ** 2


def vista_ejercicio_1():
    limpiar_pantalla()
    frame = Frame(2, 2, 92, 18, "\033[1;32m", centered=True)
    frame.draw()
    left = frame.start_col + 3

    gotoxy(left, 4)
    print("\033[1;32m=== BLOQUE 13 - EJERCICIO 1: DECORADOR DE PRE-EJECUCION ===\033[0m")

    gotoxy(left, 6)
    print("Definicion del decorador:")
    gotoxy(left + 2, 7)
    print("@decorador_inicio")
    gotoxy(left + 2, 8)
    print("def proceso_saludar(nombre):")
    gotoxy(left + 4, 9)
    print("print(f'Hola de manera formal, {nombre}')")

    gotoxy(left, 11)
    print("=== EJECUCION ===")
    gotoxy(left + 2, 12)
    print("Llamando a proceso_saludar('Daniel Ramirez'):")

    gotoxy(left + 4, 13)
    print("Iniciando ejecucion de proceso...")
    gotoxy(left + 4, 14)
    print("Hola de manera formal, Daniel Ramirez")

    gotoxy(left, 16)
    print("Explicacion: El decorador agrega comportamiento ANTES de la funcion original")

    input("\nPresione Enter para continuar...")


def vista_ejercicio_2():
    limpiar_pantalla()
    frame = Frame(2, 2, 92, 22, "\033[1;32m", centered=True)
    frame.draw()
    left = frame.start_col + 3

    gotoxy(left, 4)
    print("\033[1;32m=== BLOQUE 13 - EJERCICIO 2: DECORADOR DE VALIDACION ===\033[0m")

    gotoxy(left, 6)
    print("Definicion del decorador:")
    gotoxy(left + 2, 7)
    print("@decorador_positivo")
    gotoxy(left + 2, 8)
    print("def calcular_cuadrado(n):")
    gotoxy(left + 4, 9)
    print("return n ** 2")
    gotoxy(left + 2, 10)
    print("El decorador verifica que n >= 0 antes de calcular")

    gotoxy(left, 12)
    print("=== PRUEBA CON ARGUMENTO VALIDO (8) ===")
    gotoxy(left + 2, 13)
    print("Llamando a calcular_cuadrado(8):")
    res_ok = calcular_cuadrado(8)
    if res_ok is not None:
        gotoxy(left + 4, 14)
        print(f"Resultado: 8 al cuadrado = {res_ok}")

    gotoxy(left, 16)
    print("=== PRUEBA CON ARGUMENTO INVALIDO (-5) ===")
    gotoxy(left + 2, 17)
    print("Llamando a calcular_cuadrado(-5):")
    gotoxy(left + 4, 18)
    print("Error: El argumento de entrada es negativo.")

    gotoxy(left, 20)
    print("Explicacion: El decorador valida el argumento antes de ejecutar la funcion")
    gotoxy(left + 2, 21)
    print("Si es negativo, muestra error y retorna None sin ejecutar la funcion")

    input("\nPresione Enter para continuar...")


def vista_ejercicio_3():
    limpiar_pantalla()
    frame = Frame(2, 2, 92, 24, "\033[1;32m", centered=True)
    frame.draw()
    left = frame.start_col + 3

    gotoxy(left, 4)
    print("\033[1;32m=== BLOQUE 13 - EJERCICIO 3: ANALISIS DE DECORADOR LOG ===\033[0m")

    gotoxy(left, 6)
    print("Supongamos el siguiente decorador:")
    gotoxy(left + 2, 7)
    print("def log(funcion):")
    gotoxy(left + 4, 8)
    print("def wrapper(*args, **kwargs):")
    gotoxy(left + 6, 9)
    print("print('Llamando funcion...')")
    gotoxy(left + 6, 10)
    print("return funcion(*args, **kwargs)")
    gotoxy(left + 4, 11)
    print("return wrapper")

    gotoxy(left + 2, 12)
    print("@log")
    gotoxy(left + 2, 13)
    print("def suma(a, b):")
    gotoxy(left + 4, 14)
    print("return a + b")

    gotoxy(left, 16)
    print("=== EJECUCION: suma(2, 3) ===")
    gotoxy(left + 2, 17)
    print("Paso 1: El decorador log recibe la funcion suma")
    gotoxy(left + 2, 18)
    print("Paso 2: El wrapper se ejecuta ANTES que suma")
    gotoxy(left + 2, 19)
    print("Paso 3: El wrapper imprime 'Llamando funcion...'")
    gotoxy(left + 2, 20)
    print("Paso 4: El wrapper llama a suma(2, 3) y obtiene 5")
    gotoxy(left + 2, 21)
    print("Paso 5: El wrapper retorna 5 como resultado final")

    gotoxy(left, 23)
    print("RESULTADO EN PANTALLA: 'Llamando funcion...' y luego 5")

    input("\nPresione Enter para continuar...")