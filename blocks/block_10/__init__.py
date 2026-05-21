from core.pantalla import limpiar_pantalla, gotoxy, Frame


def vista_ejercicio_1():
    limpiar_pantalla()
    frame = Frame(2, 2, 90, 18, "\033[1;32m", centered=True)
    frame.draw()
    left = frame.start_col + 3

    gotoxy(left, 4)
    print("\033[1;32m=== BLOQUE 10 - EJERCICIO 1: METODOS DE ACCESO A DICCIONARIOS ===\033[0m")

    registro = {"nombre": "Juan", "edad": 25, "ciudad": "Guayaquil"}

    gotoxy(left, 6)
    print("Diccionario creado:")
    gotoxy(left + 2, 7)
    print(f"registro = {registro}")

    gotoxy(left, 9)
    print("=== ACCESO POR CORCHETES [] ===")
    gotoxy(left + 2, 10)
    print(f"registro['nombre']: {registro['nombre']}")
    gotoxy(left + 2, 11)
    print("Nota: Si la clave no existe, genera KeyError")

    gotoxy(left, 13)
    print("=== ACCESO SEGURO CON GET() ===")
    gotoxy(left + 2, 14)
    print(f"registro.get('ciudad'): {registro.get('ciudad')}")
    gotoxy(left + 2, 15)
    print(f"registro.get('pais'): {registro.get('pais', 'No especificado')}")
    gotoxy(left + 2, 16)
    print("Nota: get() permite valor por defecto si la clave no existe")

    input("\nPresione Enter para continuar...")


def vista_ejercicio_2():
    limpiar_pantalla()
    frame = Frame(2, 2, 90, 18, "\033[1;32m", centered=True)
    frame.draw()
    left = frame.start_col + 3

    gotoxy(left, 4)
    print("\033[1;32m=== BLOQUE 10 - EJERCICIO 2: ITERACION COMPLETA (.items) ===\033[0m")

    registro = {"nombre": "Juan", "edad": 25, "ciudad": "Guayaquil"}

    gotoxy(left, 6)
    print("Diccionario original:")
    gotoxy(left + 2, 7)
    print(f"registro = {registro}")

    gotoxy(left, 9)
    print("=== ITERACION CON .items() ===")
    gotoxy(left + 2, 10)
    print("for clave, valor in registro.items():")

    gotoxy(left, 12)
    print("=== RESULTADO ===")
    fila = 13
    for clave, valor in registro.items():
        gotoxy(left + 2, fila)
        print(f"Clave: '{clave}' -> Valor: {valor}")
        fila += 1

    gotoxy(left, fila + 1)
    print("Nota: .items() devuelve pares (clave, valor) para recorrer el diccionario")

    input("\nPresione Enter para continuar...")


def vista_ejercicio_3():
    limpiar_pantalla()
    frame = Frame(2, 2, 90, 22, "\033[1;32m", centered=True)
    frame.draw()
    left = frame.start_col + 3

    gotoxy(left, 4)
    print("\033[1;32m=== BLOQUE 10 - EJERCICIO 3: MUTACION ASOCIATIVA DIRECTA ===\033[0m")

    gotoxy(left, 6)
    print("CONCEPTO CLAVE: Los diccionarios son mutables y las variables almacenan referencias")

    datos = {"a": 1}
    gotoxy(left, 8)
    print("Paso 1 - Creacion del diccionario base:")
    gotoxy(left + 2, 9)
    print(f"datos = {datos}")

    copia = datos
    gotoxy(left, 11)
    print("Paso 2 - Asignacion por referencia:")
    gotoxy(left + 2, 12)
    print("copia = datos  # No se crea nuevo diccionario, solo nueva referencia")

    copia["b"] = 2
    gotoxy(left, 14)
    print("Paso 3 - Modificacion mediante la referencia:")
    gotoxy(left + 2, 15)
    print("copia['b'] = 2")

    gotoxy(left, 17)
    print("=== RESULTADO ===")
    gotoxy(left + 2, 18)
    print(f"Diccionario base (datos): {datos}")
    gotoxy(left + 2, 19)
    print(f"Instancia referenciada (copia): {copia}")

    gotoxy(left, 21)
    print("CONCLUSION: Ambos modifican la misma referencia. Use .copy() para evitarlo.")
    gotoxy(left + 2, 22)
    print("copia_real = datos.copy()  # Crea un diccionario independiente")

    input("\nPresione Enter para continuar...")