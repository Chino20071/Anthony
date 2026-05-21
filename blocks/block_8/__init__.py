from core.pantalla import limpiar_pantalla, gotoxy, Frame


def vista_ejercicio_1():
    limpiar_pantalla()
    frame = Frame(2, 2, 90, 18, "\033[1;32m", centered=True)
    frame.draw()
    left = frame.start_col + 3

    gotoxy(left, 4)
    print("\033[1;32m=== BLOQUE 8 - EJERCICIO 1: METODOS DE MODIFICACION DE LISTAS ===\033[0m")

    gotoxy(left, 6)
    print("Creacion de lista inicial: items = ['Computadora']")

    items = ["Computadora"]
    gotoxy(left, 7)
    print(f"Paso 1 - Lista inicial: {items}")

    items.append("Teclado")
    gotoxy(left, 8)
    print(f"Paso 2 - Despues de append('Teclado'): {items}")

    items.append("Monitor")
    gotoxy(left, 9)
    print(f"Paso 3 - Despues de append('Monitor'): {items}")

    items.append("Impresora")
    gotoxy(left, 10)
    print(f"Paso 4 - Despues de append('Impresora'): {items}")

    gotoxy(left, 12)
    print("Aplicando metodo sort() para ordenar alfabeticamente:")
    items.sort()
    gotoxy(left, 13)
    print(f"Lista ordenada con sort(): {items}")

    gotoxy(left, 15)
    print("Explicacion: append() agrega al final, sort() ordena in-place (modifica la original)")

    input("\nPresione Enter para continuar...")


def vista_ejercicio_2():
    limpiar_pantalla()
    frame = Frame(2, 2, 90, 18, "\033[1;32m", centered=True)
    frame.draw()
    left = frame.start_col + 3

    gotoxy(left, 4)
    print("\033[1;32m=== BLOQUE 8 - EJERCICIO 2: OPERACIONES DE AGREGACION INTEGRADA ===\033[0m")

    muestras = [5, 3, 8, 1, 9, 3]

    gotoxy(left, 6)
    print("=== DATOS ANALIZADOS ===")
    gotoxy(left + 2, 7)
    print(f"Lista original: {muestras}")
    gotoxy(left + 2, 8)
    print(f"Cantidad de elementos (len): {len(muestras)}")

    gotoxy(left, 10)
    print("=== RESULTADOS DE AGREGACION ===")
    gotoxy(left + 2, 11)
    print(f"Suma total (sum):     {sum(muestras)}")
    gotoxy(left + 2, 12)
    print(f"Valor maximo (max):   {max(muestras)}")
    gotoxy(left + 2, 13)
    print(f"Valor minimo (min):   {min(muestras)}")

    gotoxy(left, 15)
    print("Nota: Estas funciones no modifican la lista original")

    input("\nPresione Enter para continuar...")


def vista_ejercicio_3():
    limpiar_pantalla()
    frame = Frame(2, 2, 90, 22, "\033[1;32m", centered=True)
    frame.draw()
    left = frame.start_col + 3

    gotoxy(left, 4)
    print("\033[1;32m=== BLOQUE 8 - EJERCICIO 3: MUTABILIDAD Y APUNTADORES EN MEMORIA ===\033[0m")

    gotoxy(left, 6)
    print("CONCEPTO CLAVE: Las listas son mutables y las variables almacenan referencias")

    origen = [1, 2, 3]
    gotoxy(left, 8)
    print("Paso 1 - Creacion de lista original:")
    gotoxy(left + 2, 9)
    print(f"origen = {origen}")

    referencia = origen
    gotoxy(left, 11)
    print("Paso 2 - Asignacion por referencia:")
    gotoxy(left + 2, 12)
    print("referencia = origen  # No se crea nueva lista, solo nueva referencia")

    referencia.append(4)
    gotoxy(left, 14)
    print("Paso 3 - Modificacion mediante la referencia:")
    gotoxy(left + 2, 15)
    print("referencia.append(4)")

    gotoxy(left, 17)
    print("=== RESULTADO ===")
    gotoxy(left + 2, 18)
    print(f"Lista original (origen):          {origen}")
    gotoxy(left + 2, 19)
    print(f"Lista referenciada (referencia):  {referencia}")

    gotoxy(left, 21)
    print("EXPLICACION: Ambas variables apuntan al mismo objeto en memoria RAM")
    gotoxy(left, 22)
    print("             Modificar una afecta a la otra porque comparten la referencia")

    input("\nPresione Enter para continuar...")