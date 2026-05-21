from core.pantalla import limpiar_pantalla, gotoxy, Frame
import main


def vista_ejercicio_1():
    limpiar_pantalla()
    frame = Frame(2, 2, 85, 16, "\033[1;32m", centered=True)
    frame.draw()
    left = frame.start_col + 3

    gotoxy(left, 4)
    print("\033[1;32m=== BLOQUE 4 - EJERCICIO 1: ENTRADA Y FORMATEO ===\033[0m")

    gotoxy(left, 6)
    print("Instruccion: Ingrese los datos solicitados")

    nombre = main.app_instance.input_text_quality("Ingrese su nombre", x=left, y=7)
    edad = main.app_instance.input_integer_quality("Ingrese su edad", 1, 120, x=left, y=8)

    gotoxy(left, 10)
    print(f"Mensaje personalizado: ¡Hola {nombre}, veo que tienes {edad} años!")
    gotoxy(left, 11)
    print("(Se utilizo un f-string para formatear el mensaje)")

    input("\nPresione Enter para continuar...")


def vista_ejercicio_2():
    limpiar_pantalla()
    frame = Frame(2, 2, 85, 18, "\033[1;32m", centered=True)
    frame.draw()
    left = frame.start_col + 3

    gotoxy(left, 4)
    print("\033[1;32m=== BLOQUE 4 - EJERCICIO 2: CALCULO DE SUMA Y PROMEDIO ===\033[0m")

    gotoxy(left, 6)
    print("Ingrese dos numeros enteros para calcular su suma y promedio:")

    num1 = main.app_instance.input_integer_quality(
        "Ingrese el primer numero entero", -999999, 999999, x=left, y=7
    )
    num2 = main.app_instance.input_integer_quality(
        "Ingrese el segundo numero entero", -999999, 999999, x=left, y=8
    )

    suma = num1 + num2
    promedio = suma / 2

    gotoxy(left, 10)
    print("=== RESULTADOS ===")
    gotoxy(left + 2, 11)
    print(f"Suma: {num1} + {num2} = {suma}")
    gotoxy(left + 2, 12)
    print(f"Promedio: ({num1} + {num2}) / 2 = {promedio:.2f}")
    gotoxy(left, 14)
    print("Nota: El promedio se calculo con division decimal (/), no entera (//)")

    input("\nPresione Enter para continuar...")


def vista_ejercicio_3():
    limpiar_pantalla()
    frame = Frame(2, 2, 85, 20, "\033[1;32m", centered=True)
    frame.draw()
    left = frame.start_col + 3

    gotoxy(left, 4)
    print("\033[1;32m=== BLOQUE 4 - EJERCICIO 3: CONCATENACION POR DEFECTO DE INPUT ===\033[0m")

    gotoxy(left, 6)
    print("IMPORTANTE: input() SIEMPRE devuelve un string (texto)")
    gotoxy(left, 7)
    print("   Aunque el usuario ingrese numeros, se guardan como texto.")

    gotoxy(left, 9)
    valor = input("Ingrese cualquier numero (se conservara como texto): ").strip()

    if not valor:
        valor = "10"
        gotoxy(left, 11)
        print("(No se ingreso ningun valor, se usara '10' por defecto)")

    resultado = valor + "5"

    gotoxy(left, 13)
    print("=== OPERACION REALIZADA ===")
    gotoxy(left + 2, 14)
    print(f"valor ingresado (tipo str): '{valor}'")
    gotoxy(left + 2, 15)
    print(f"concatenamos: '{valor}' + '5'")
    gotoxy(left + 2, 16)
    print(f"Resultado (tipo str): '{resultado}'")

    gotoxy(left, 18)
    print("CONCLUSION: Sin conversion a numero, el operador '+' CONCATENA textos")
    gotoxy(left, 19)
    print("   '10' + '5' = '105' (no es suma matematica)")

    input("\nPresione Enter para continuar...")