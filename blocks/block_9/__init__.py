from core.pantalla import limpiar_pantalla, gotoxy, Frame


def vista_ejercicio_1():
    limpiar_pantalla()
    frame = Frame(2, 2, 90, 20, "\033[1;32m", centered=True)
    frame.draw()
    left = frame.start_col + 3

    gotoxy(left, 4)
    print("\033[1;32m=== BLOQUE 9 - EJERCICIO 1: INMUTABILIDAD DE LAS TUPLAS ===\033[0m")

    gotoxy(left, 6)
    print("Creacion de una tupla con 4 elementos:")
    tupla_ejemplo = (10, 20, 30, 40)
    gotoxy(left + 2, 7)
    print(f"tupla = {tupla_ejemplo}")

    gotoxy(left, 9)
    print("Intento de modificacion del primer elemento:")
    gotoxy(left + 2, 10)
    print("tupla[0] = 100  # Esto deberia generar un error")

    gotoxy(left, 12)
    print("=== RESULTADO ===")
    try:
        tupla_ejemplo[0] = 100
    except TypeError as err:
        gotoxy(left + 2, 13)
        print(f"\033[1;31mError capturado: {err}\033[0m")

    gotoxy(left, 15)
    print("EXPLICACION: Las tuplas son INMUTABLES, no se pueden modificar")
    gotoxy(left + 2, 16)
    print("una vez creadas. Intentar asignar un nuevo valor genera TypeError.")
    gotoxy(left + 2, 17)
    print("Las listas si son mutables, las tuplas no.")

    input("\nPresione Enter para continuar...")


def vista_ejercicio_2():
    limpiar_pantalla()
    frame = Frame(2, 2, 90, 20, "\033[1;32m", centered=True)
    frame.draw()
    left = frame.start_col + 3

    gotoxy(left, 4)
    print("\033[1;32m=== BLOQUE 9 - EJERCICIO 2: UNPACKING DE TUPLAS ===\033[0m")

    gotoxy(left, 6)
    print("Tupla original con 4 elementos:")
    valores = (100, 200, 300, 400)
    gotoxy(left + 2, 7)
    print(f"valores = {valores}")

    gotoxy(left, 9)
    print("Aplicando unpacking con *resto:")
    gotoxy(left + 2, 10)
    print("a, b, *resto = valores")

    a, b, *resto = valores

    gotoxy(left, 12)
    print("=== RESULTADOS ===")
    gotoxy(left + 2, 13)
    print(f"a = {a}")
    gotoxy(left + 2, 14)
    print(f"b = {b}")
    gotoxy(left + 2, 15)
    print(f"resto = {resto}")

    gotoxy(left, 17)
    print("EXPLICACION: *resto captura los elementos restantes como una lista")
    gotoxy(left + 2, 18)
    print("El asterisco (*) permite desempaquetar multiples elementos.")

    input("\nPresione Enter para continuar...")


def vista_ejercicio_3():
    limpiar_pantalla()
    frame = Frame(2, 2, 90, 18, "\033[1;32m", centered=True)
    frame.draw()
    left = frame.start_col + 3

    gotoxy(left, 4)
    print("\033[1;32m=== BLOQUE 9 - EJERCICIO 3: RECORRIDO DE COORDENADAS ===\033[0m")

    gotoxy(left, 6)
    print("Lista de coordenadas (cada coordenada es una tupla de 2 elementos):")
    coordenadas = [(1, 2), (3, 4), (5, 6), (7, 8)]
    gotoxy(left + 2, 7)
    print(f"coordenadas = {coordenadas}")

    gotoxy(left, 9)
    print("=== RECORRIDO CON FOR ===")
    gotoxy(left + 2, 10)
    print("for x, y in coordenadas:")
    gotoxy(left + 2, 11)
    print("    print(f'x={x}, y={y}')")

    gotoxy(left, 13)
    print("=== RESULTADO ===")
    fila = 14
    for x, y in coordenadas:
        gotoxy(left + 2, fila)
        print(f"x={x}, y={y}")
        fila += 1

    input("\nPresione Enter para continuar...")