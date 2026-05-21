from core.pantalla import limpiar_pantalla, gotoxy, Frame
import main


def vista_ejercicio_1():
    limpiar_pantalla()
    frame = Frame(2, 2, 85, 16, "\033[1;32m", centered=True)
    frame.draw()
    left = frame.start_col + 3

    gotoxy(left, 4)
    print("\033[1;32m=== BLOQUE 5 - EJERCICIO 1: PAR O IMPAR ===\033[0m")

    gotoxy(left, 6)
    print("Instruccion: Ingrese un numero para determinar si es par o impar")

    numero = main.app_instance.input_integer_quality(
        "Ingrese un numero entero", -999999, 999999, x=left, y=7
    )

    gotoxy(left, 10)
    if numero % 2 == 0:
        print(f"El numero {numero} es: \033[1;32mPar\033[0m")
    else:
        print(f"El numero {numero} es: \033[1;33mImpar\033[0m")

    gotoxy(left, 12)
    print("Explicacion: Se usa el operador modulo (%) para obtener el residuo de la division por 2")

    input("\nPresione Enter para continuar...")


def vista_ejercicio_2():
    limpiar_pantalla()
    frame = Frame(2, 2, 85, 18, "\033[1;32m", centered=True)
    frame.draw()
    left = frame.start_col + 3

    gotoxy(left, 4)
    print("\033[1;32m=== BLOQUE 5 - EJERCICIO 2: CALIFICACION POR LETRAS ===\033[0m")

    gotoxy(left, 6)
    print("Instruccion: Ingrese una calificacion numerica (0-100) para obtener su equivalencia en letra")

    nota = main.app_instance.input_integer_quality(
        "Ingrese la calificacion numerica (0-100)", 0, 100, x=left, y=7
    )

    gotoxy(left, 9)
    print("=== TABLA DE EQUIVALENCIAS ===")
    gotoxy(left + 2, 10)
    print("90-100 -> A (Sobresaliente)")
    gotoxy(left + 2, 11)
    print("80-89  -> B (Muy Bueno)")
    gotoxy(left + 2, 12)
    print("70-79  -> C (Bueno)")
    gotoxy(left + 2, 13)
    print("0-69   -> D (Necesita Mejorar)")

    gotoxy(left, 15)
    if nota >= 90:
        print(f"La calificacion {nota} equivale a: \033[1;32mA\033[0m (Sobresaliente)")
    elif nota >= 80:
        print(f"La calificacion {nota} equivale a: \033[1;32mB\033[0m (Muy Bueno)")
    elif nota >= 70:
        print(f"La calificacion {nota} equivale a: \033[1;33mC\033[0m (Bueno)")
    else:
        print(f"La calificacion {nota} equivale a: \033[1;31mD\033[0m (Necesita Mejorar)")

    input("\nPresione Enter para continuar...")


def vista_ejercicio_3():
    limpiar_pantalla()
    frame = Frame(2, 2, 85, 18, "\033[1;32m", centered=True)
    frame.draw()
    left = frame.start_col + 3

    gotoxy(left, 4)
    print("\033[1;32m=== BLOQUE 5 - EJERCICIO 3: LOGIN DE USUARIO ===\033[0m")

    gotoxy(left, 6)
    print("Sistema de Autenticacion")
    gotoxy(left, 7)
    print("Credenciales validas: usuario='admin' | contrasena='123'")

    usuario = main.app_instance.input_text_quality("Ingrese su usuario", x=left, y=9)
    clave = main.app_instance.input_text_quality("Ingrese su contrasena", x=left, y=11)

    gotoxy(left, 13)
    if usuario == "admin" and clave == "123":
        print("\033[1;32m=== BIENVENIDO AL SISTEMA ===\033[0m")
        gotoxy(left + 2, 14)
        print("Acceso concedido. Tiene permisos de administrador.")
    else:
        print("\033[1;31m=== ACCESO DENEGADO ===\033[0m")
        gotoxy(left + 2, 14)
        print("Usuario o contrasena incorrectos.")
        gotoxy(left + 2, 15)
        print("Intente nuevamente.")

    gotoxy(left, 17)
    print("Nota: Se uso el operador 'and' para verificar ambas condiciones simultaneamente")

    input("\nPresione Enter para continuar...")