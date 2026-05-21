from core.pantalla import limpiar_pantalla, gotoxy, Frame
import main


def vista_ejercicio_1():
    limpiar_pantalla()
    frame = Frame(2, 2, 92, 18, "\033[1;32m", centered=True)
    frame.draw()
    left = frame.start_col + 3

    gotoxy(left, 4)
    print("\033[1;32m=== BLOQUE 12 - EJERCICIO 1: CAPTURA DE VALUEERROR ===\033[0m")

    gotoxy(left, 6)
    print("El ValueError ocurre cuando se intenta convertir un texto no numerico a entero")

    texto = main.app_instance.input_text_quality(
        "Ingrese un texto para forzar error", x=left, y=7
    )

    try:
        numero = int(texto)
        gotoxy(left, 10)
        print(f"\033[1;32mConversion exitosa: {numero}\033[0m")
        gotoxy(left + 2, 11)
        print("El valor ingresado era numerico, no hubo error")
    except ValueError as error:
        gotoxy(left, 10)
        print(f"\033[1;31mError capturado: {error}\033[0m")
        gotoxy(left + 2, 11)
        print("Tipo de error: ValueError - conversion invalida")

    input("\nPresione Enter para continuar...")


def vista_ejercicio_2():
    limpiar_pantalla()
    frame = Frame(2, 2, 92, 18, "\033[1;32m", centered=True)
    frame.draw()
    left = frame.start_col + 3

    gotoxy(left, 4)
    print("\033[1;32m=== BLOQUE 12 - EJERCICIO 2: CAPTURA DE INDEXERROR ===\033[0m")

    lista = [10, 20, 30]

    gotoxy(left, 6)
    print("El IndexError ocurre cuando se accede a un indice fuera del rango de la lista")
    gotoxy(left, 7)
    print(f"Lista creada: {lista}")
    gotoxy(left, 8)
    print(f"Indices validos: 0 a {len(lista) - 1} (total {len(lista)} elementos)")
    gotoxy(left, 9)
    print("Intentando acceder al indice 5...")

    try:
        elemento = lista[5]
        gotoxy(left, 11)
        print(f"Elemento encontrado: {elemento}")
    except IndexError as error:
        gotoxy(left, 11)
        print(f"\033[1;31mError capturado: {error}\033[0m")
        gotoxy(left + 2, 12)
        print("Tipo de error: IndexError - indice fuera de rango")

    input("\nPresione Enter para continuar...")


def vista_ejercicio_3():
    limpiar_pantalla()
    frame = Frame(2, 2, 92, 22, "\033[1;32m", centered=True)
    frame.draw()
    left = frame.start_col + 3

    gotoxy(left, 4)
    print("\033[1;32m=== BLOQUE 12 - EJERCICIO 3: CAPTURA MULTIPLE (VALUEERROR Y ZERODIVISIONERROR) ===\033[0m")

    gotoxy(left, 6)
    print("Este programa captura dos tipos de error:")
    gotoxy(left + 2, 7)
    print("- ValueError: si el usuario ingresa texto en lugar de numeros")
    gotoxy(left + 2, 8)
    print("- ZeroDivisionError: si el divisor es cero")

    gotoxy(left, 10)
    print("=== INGRESO DE DATOS ===")

    try:
        dividendo = main.app_instance.input_integer_quality(
            "Ingrese el dividendo", -999999, 999999, x=left, y=12
        )
        divisor = main.app_instance.input_integer_quality(
            "Ingrese el divisor", -999999, 999999, x=left, y=14
        )

        gotoxy(left, 16)
        print("=== CALCULO ===")
        resultado = dividendo / divisor
        gotoxy(left + 2, 17)
        print(f"{dividendo} / {divisor} = {resultado}")

    except ValueError as error:
        gotoxy(left, 16)
        print(f"\033[1;31mError capturado (ValueError): {error}\033[0m")
        gotoxy(left + 2, 17)
        print("Se ingreso un valor no numerico o invalido")

    except ZeroDivisionError as error:
        gotoxy(left, 16)
        print(f"\033[1;31mError capturado (ZeroDivisionError): {error}\033[0m")
        gotoxy(left + 2, 17)
        print("No se puede dividir por cero")

    input("\nPresione Enter para continuar...")