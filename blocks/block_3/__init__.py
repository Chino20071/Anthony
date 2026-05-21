from core.pantalla import limpiar_pantalla, gotoxy, Frame


def vista_ejercicio_1():
    limpiar_pantalla()
    frame = Frame(2, 2, 85, 18, "\033[1;32m", centered=True)
    frame.draw()
    left = frame.start_col + 3

    gotoxy(left, 4)
    print("\033[1;32m=== BLOQUE 3 - EJERCICIO 1: OPERADORES ARITMÉTICOS (a=20, b=4) ===\033[0m")

    a, b = 20, 4

    gotoxy(left, 6)
    print(f"Suma (a + b):           {a + b}  -> El operador '+' suma dos números")
    gotoxy(left, 7)
    print(f"Resta (a - b):          {a - b}  -> El operador '-' resta dos números")
    gotoxy(left, 8)
    print(f"Multiplicación (a * b): {a * b}  -> El operador '*' multiplica dos números")
    gotoxy(left, 9)
    print(f"División decimal (a/b): {a / b}  -> El operador '/' devuelve resultado decimal")
    gotoxy(left, 10)
    print(f"División entera (a//b): {a // b} -> El operador '//' trunca el resultado")
    gotoxy(left, 11)
    print(f"Módulo / Residuo (a%b): {a % b}  -> El operador '%' devuelve el resto")
    gotoxy(left, 12)
    print(f"Potencia (a ** b):      {a ** b} -> El operador '**' eleva a la potencia")
    gotoxy(left, 14)
    print("Nota: a = 20, b = 4")

    input("\nPresione Enter para continuar...")


def vista_ejercicio_2():
    limpiar_pantalla()
    frame = Frame(2, 2, 85, 18, "\033[1;32m", centered=True)
    frame.draw()
    left = frame.start_col + 3

    gotoxy(left, 4)
    print("\033[1;32m=== BLOQUE 3 - EJERCICIO 2: IDENTIDAD VS CONTENIDO (== frente a is) ===\033[0m")

    lista_x = [1, 2]
    lista_y = [1, 2]
    lista_z = lista_x

    gotoxy(left, 6)
    print(f"Lista X: {lista_x} | Lista Y: {lista_y} | Lista Z = Lista X")
    gotoxy(left, 8)
    print("=== COMPARACIÓN DE CONTENIDO (==) ===")
    gotoxy(left + 2, 9)
    print(f"lista_x == lista_y -> {lista_x == lista_y} (True porque tienen los mismos valores)")

    gotoxy(left, 11)
    print("=== COMPARACIÓN DE REFERENCIA (is) ===")
    gotoxy(left + 2, 12)
    print(f"lista_x is lista_y -> {lista_x is lista_y} (False porque son objetos diferentes en memoria)")
    gotoxy(left + 2, 13)
    print(f"lista_x is lista_z -> {lista_x is lista_z} (True porque apuntan al mismo objeto)")

    gotoxy(left, 15)
    print("Explicación: '==' compara el CONTENIDO, 'is' compara si es el MISMO OBJETO en memoria")

    input("\nPresione Enter para continuar...")


def vista_ejercicio_3():
    limpiar_pantalla()
    frame = Frame(2, 2, 85, 22, "\033[1;32m", centered=True)
    frame.draw()
    left = frame.start_col + 3

    gotoxy(left, 4)
    print("\033[1;32m=== BLOQUE 3 - EJERCICIO 3: PRECEDENCIA DE OPERADORES ===\033[0m")

    gotoxy(left, 6)
    print("Expresión original: 2 + 1 * 2 % 2 + (2**1)//2")
    gotoxy(left, 8)
    print("=== PASO A PASO (de mayor a menor precedencia) ===")
    gotoxy(left + 2, 9)
    print("1° Paréntesis: (2**1) = 2")
    gotoxy(left + 2, 10)
    print("   Expresión queda: 2 + 1 * 2 % 2 + 2//2")
    gotoxy(left + 2, 11)
    print("2° Potencia: no hay más")
    gotoxy(left + 2, 12)
    print("3° Multiplicación, División, Módulo (de izquierda a derecha):")
    gotoxy(left + 4, 13)
    print("1 * 2 = 2")
    gotoxy(left + 4, 14)
    print("2 % 2 = 0")
    gotoxy(left + 4, 15)
    print("2//2 = 1")
    gotoxy(left + 2, 16)
    print("   Expresión queda: 2 + 0 + 1")
    gotoxy(left + 2, 17)
    print("4° Suma y Resta (de izquierda a derecha):")
    gotoxy(left + 4, 18)
    print("2 + 0 = 2")
    gotoxy(left + 4, 19)
    print("2 + 1 = 3")

    x = 2 + 1 * 2 % 2 + (2**1)//2
    gotoxy(left, 21)
    print(f"\033[1;33mRESULTADO FINAL: x = {x}\033[0m")

    input("\nPresione Enter para continuar...")