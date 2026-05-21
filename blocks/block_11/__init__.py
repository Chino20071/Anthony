from core.pantalla import limpiar_pantalla, gotoxy, Frame


def vista_ejercicio_1():
    limpiar_pantalla()
    frame = Frame(2, 2, 92, 22, "\033[1;32m", centered=True)
    frame.draw()
    left = frame.start_col + 3

    gotoxy(left, 4)
    print("\033[1;32m=== BLOQUE 11 - EJERCICIO 1: OPERACIONES CON CONJUNTOS ===\033[0m")

    gotoxy(left, 6)
    print("Definicion de dos conjuntos:")
    A = {1, 2, 3, 4}
    B = {3, 4, 5, 6}
    gotoxy(left + 2, 7)
    print(f"A = {A}")
    gotoxy(left + 2, 8)
    print(f"B = {B}")

    gotoxy(left, 10)
    print("=== OPERACIONES MATEMATICAS ===")

    gotoxy(left + 2, 11)
    print(f"Union (A | B):                {A | B}")
    gotoxy(left + 2, 12)
    print("-> Elementos que estan en A o en B")

    gotoxy(left + 2, 13)
    print(f"Interseccion (A & B):         {A & B}")
    gotoxy(left + 2, 14)
    print("-> Elementos que estan en A y en B")

    gotoxy(left + 2, 15)
    print(f"Diferencia (A - B):           {A - B}")
    gotoxy(left + 2, 16)
    print("-> Elementos que estan en A pero no en B")

    gotoxy(left + 2, 17)
    print(f"Diferencia (B - A):           {B - A}")
    gotoxy(left + 2, 18)
    print("-> Elementos que estan en B pero no en A")

    gotoxy(left + 2, 19)
    print(f"Diferencia simetrica (A ^ B): {A ^ B}")
    gotoxy(left + 2, 20)
    print("-> Elementos que estan en A o en B, pero no en ambos")

    input("\nPresione Enter para continuar...")


def vista_ejercicio_2():
    limpiar_pantalla()
    frame = Frame(2, 2, 92, 18, "\033[1;32m", centered=True)
    frame.draw()
    left = frame.start_col + 3

    gotoxy(left, 4)
    print("\033[1;32m=== BLOQUE 11 - EJERCICIO 2: ELIMINACION DE DUPLICADOS ===\033[0m")

    gotoxy(left, 6)
    print("Lista original con elementos duplicados:")
    lista_con_duplicados = [1, 2, 2, 3, 3, 3, 4]
    gotoxy(left + 2, 7)
    print(f"lista = {lista_con_duplicados}")

    gotoxy(left, 9)
    print("=== PROCESO DE ELIMINACION ===")
    gotoxy(left + 2, 10)
    print("Paso 1: convertir a set (elimina duplicados automaticamente)")
    conjunto_sin_dup = set(lista_con_duplicados)
    gotoxy(left + 4, 11)
    print(f"set(lista) = {conjunto_sin_dup}")

    gotoxy(left + 2, 12)
    print("Paso 2: convertir de vuelta a lista")
    lista_sin_duplicados = list(conjunto_sin_dup)
    gotoxy(left + 4, 13)
    print(f"list(set(lista)) = {lista_sin_duplicados}")

    gotoxy(left, 15)
    print("=== RESULTADO FINAL ===")
    gotoxy(left + 2, 16)
    print(f"Lista original:       {lista_con_duplicados}")
    gotoxy(left + 2, 17)
    print(f"Lista sin duplicados: {lista_sin_duplicados}")

    input("\nPresione Enter para continuar...")


def vista_ejercicio_3():
    limpiar_pantalla()
    frame = Frame(2, 2, 92, 24, "\033[1;32m", centered=True)
    frame.draw()
    left = frame.start_col + 3

    gotoxy(left, 4)
    print("\033[1;32m=== BLOQUE 11 - EJERCICIO 3: DIFERENCIA SIMETRICA ===\033[0m")

    gotoxy(left, 6)
    print("Definicion de dos conjuntos:")
    A = {1, 2, 3, 4}
    B = {3, 4, 5, 6}
    gotoxy(left + 2, 7)
    print(f"A = {A}")
    gotoxy(left + 2, 8)
    print(f"B = {B}")

    gotoxy(left, 10)
    print("=== CALCULO DE (A | B) - (A & B) ===")

    union = A | B
    interseccion = A & B
    resultado = union - interseccion

    gotoxy(left + 2, 11)
    print(f"Paso 1 - Union (A | B):            {union}")
    gotoxy(left + 2, 12)
    print(f"Paso 2 - Interseccion (A & B):     {interseccion}")
    gotoxy(left + 2, 13)
    print(f"Paso 3 - (A | B) - (A & B):        {resultado}")

    gotoxy(left, 15)
    print("=== COMPARACION CON DIFERENCIA SIMETRICA ===")
    simetrica = A ^ B
    gotoxy(left + 2, 16)
    print(f"Diferencia simetrica (A ^ B): {simetrica}")

    gotoxy(left, 18)
    print("=== EXPLICACION ===")
    gotoxy(left + 2, 19)
    print("(A | B) - (A & B) es equivalente a la diferencia simetrica (A ^ B)")
    gotoxy(left + 2, 20)
    print("Este conjunto contiene los elementos que NO estan en ambos conjuntos.")
    gotoxy(left + 2, 21)
    print("Es decir: elementos que estan en A o en B, pero no en la interseccion.")

    gotoxy(left, 23)
    print("CONCLUSION: (A|B) - (A&B) = A ^ B = diferencia simetrica")

    input("\nPresione Enter para continuar...")