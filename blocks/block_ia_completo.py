# blocks/block_ia_completo.py
import json
import os
import shutil
import time
from functools import reduce
from core.pantalla import limpiar_pantalla, gotoxy, Frame


# ==================== AYUDAS DE LAYOUT ====================

def ancho_terminal():
    try:
        return shutil.get_terminal_size().columns
    except Exception:
        return 100


def frame_centrado(start_row, width, height, color="\033[1;32m"):
    cols = ancho_terminal()
    start_col = max(2, (cols - width) // 2)
    return Frame(start_col, start_row, width, height, color)


def left_interno(frame, margen=3):
    return frame.startcol + margen


# ==================== CLASES ====================

class Persona:
    def __init__(self, nombre, edad):
        self.nombre = nombre
        self.edad = edad


class Cliente:
    def __init__(self, nombre):
        self.nombre = nombre


class Producto:
    def __init__(self, codigo, nombre, precio):
        if precio < 0:
            raise ValueError("El precio no puede ser negativo")
        self.codigo = codigo
        self.nombre = nombre
        self.precio = precio


class Estudiante:
    def __init__(self, nombre, notas=None):
        self.nombre = nombre
        self.notas = [] if notas is None else notas

    @classmethod
    def desde_diccionario(cls, datos):
        return cls(datos["nombre"], datos.get("notas"))


class DataStructureWrapper:
    def procesar_datos(self, left=5, fila=11):
        text_string = "Estructuras"
        items_list = [100, 200, 300, 400, 500]
        mapped_dictionary = {"id_code": 99, "status": "active"}

        gotoxy(left, fila)
        print(f"Primer caracter de str: '{text_string[0]}'")
        gotoxy(left, fila + 1)
        print(f"Ultimo elemento de list: {items_list[-1]}")
        gotoxy(left, fila + 2)
        print(f"Valor por clave del dict: {mapped_dictionary['id_code']}")


# ==================== FUNCIONES AUXILIARES ====================

def multiplicar(a, b, c):
    return a * b * c


def solo_letras(texto):
    if not texto:
        return False
    for c in texto:
        if not (c.isalpha() or c.isspace()):
            return False
    return True


def solo_numeros(texto):
    if not texto:
        return False
    punto_encontrado = False
    for i, c in enumerate(texto):
        if c == ".":
            if punto_encontrado:
                return False
            punto_encontrado = True
        elif c == "-":
            if i != 0:
                return False
        elif not c.isdigit():
            return False
    return True


def input_con_validacion(mensaje, tipo="texto", x=None, y=None):
    while True:
        if x is not None and y is not None:
            gotoxy(x, y)
            print(" " * 70, end="")
            gotoxy(x, y)

        entrada = input(mensaje).strip()

        if not entrada:
            if x is not None and y is not None:
                gotoxy(x, y + 1)
                print("\033[1;31mError: No puede estar vacio.\033[0m")
                time.sleep(1)
                gotoxy(x, y + 1)
                print(" " * 70, end="")
            continue

        if tipo == "numero":
            if solo_numeros(entrada):
                return entrada
            else:
                if x is not None and y is not None:
                    gotoxy(x, y + 1)
                    print("\033[1;31mError: Debe ingresar solo numeros.\033[0m")
                    time.sleep(1)
                    gotoxy(x, y + 1)
                    print(" " * 70, end="")
        elif tipo == "texto":
            if solo_letras(entrada):
                return entrada
            else:
                if x is not None and y is not None:
                    gotoxy(x, y + 1)
                    print("\033[1;31mError: Debe ingresar solo letras y espacios.\033[0m")
                    time.sleep(1)
                    gotoxy(x, y + 1)
                    print(" " * 70, end="")


def input_rango(mensaje, minimo, maximo, x=None, y=None):
    while True:
        if x is not None and y is not None:
            gotoxy(x, y)
            print(" " * 70, end="")
            gotoxy(x, y)

        entrada = input(mensaje).strip()

        if not entrada:
            if x is not None and y is not None:
                gotoxy(x, y + 1)
                print("\033[1;31mError: No puede estar vacio.\033[0m")
                time.sleep(1)
                gotoxy(x, y + 1)
                print(" " * 70, end="")
            continue

        if solo_numeros(entrada):
            valor = float(entrada) if "." in entrada else int(entrada)
            if minimo <= valor <= maximo:
                return valor
            else:
                if x is not None and y is not None:
                    gotoxy(x, y + 1)
                    print(f"\033[1;31mError: Debe estar entre {minimo} y {maximo}.\033[0m")
                    time.sleep(1)
                    gotoxy(x, y + 1)
                    print(" " * 70, end="")
        else:
            if x is not None and y is not None:
                gotoxy(x, y + 1)
                print("\033[1;31mError: Debe ingresar solo numeros.\033[0m")
                time.sleep(1)
                gotoxy(x, y + 1)
                print(" " * 70, end="")


# ==================== EJERCICIOS ====================

def vista_ejercicio_0():
    limpiar_pantalla()
    frame = frame_centrado(2, 92, 16)
    frame.draw()
    left = left_interno(frame)

    gotoxy(left, 4)
    print("\033[1;32m=== BLOQUE 0: INTRODUCCION A LA POO ===\033[0m")
    gotoxy(left, 6)
    print("1. Clases Biblioteca: Libro, Usuario, Prestamo, Autor, Categoria.")
    gotoxy(left, 8)
    print("2. Instancias de Persona:")

    p1 = Persona("Daniel Ramirez", 20)
    p2 = Persona("Ana Narvaez", 25)
    p3 = Persona("Carlos Mendoza", 32)

    gotoxy(left + 2, 9)
    print(f"Persona 1: {p1.nombre} - {p1.edad} anos")
    gotoxy(left + 2, 10)
    print(f"Persona 2: {p2.nombre} - {p2.edad} anos")
    gotoxy(left + 2, 11)
    print(f"Persona 3: {p3.nombre} - {p3.edad} anos")
    gotoxy(left, 13)
    print("3. Diferencia Clase vs Objeto:")
    gotoxy(left + 2, 14)
    print("Clase es el molde, Objeto es la instancia real.")
    input("\nPresione Enter para continuar...")


def vista_ejercicio_1():
    limpiar_pantalla()
    frame = frame_centrado(2, 92, 16)
    frame.draw()
    left = left_interno(frame)

    gotoxy(left, 4)
    print("\033[1;32m=== BLOQUE 1: CONSTRUCTOR Y VALIDACIONES ===\033[0m")

    try:
        p1 = Producto("P001", "Laptop", 900)
        p2 = Producto("P002", "Mouse", 25)
        gotoxy(left, 6)
        print(f"Productos validos: {p1.nombre} (${p1.precio}) y {p2.nombre} (${p2.precio})")
        gotoxy(left, 8)
        print("Intentando instanciar Producto('P003', 'Teclado', -10)...")
        Producto("P003", "Teclado", -10)
    except ValueError as e:
        gotoxy(left, 9)
        print(f"\033[1;31mError capturado: {e}\033[0m")

    est = Estudiante("Daniel")
    est_fabrica = Estudiante.desde_diccionario({"nombre": "Ana Maria", "notas": [9, 10, 8]})
    gotoxy(left, 11)
    print(f"Estudiante base: {est.nombre} -> {est.notas}")
    gotoxy(left, 12)
    print(f"Estudiante desde dict: {est_fabrica.nombre} -> {est_fabrica.notas}")
    input("\nPresione Enter para continuar...")


def vista_ejercicio_2():
    limpiar_pantalla()
    frame = frame_centrado(2, 92, 18)
    frame.draw()
    left = left_interno(frame)

    gotoxy(left, 4)
    print("\033[1;32m=== BLOQUE 2: VARIABLES Y TIPOS DE DATOS ===\033[0m")

    entero = 19
    flotante = 3.14
    cadena = "Hola Python"
    booleano = True
    lista = [10, 20, 30, 40, 50]

    gotoxy(left, 6)
    print(f"int: {entero} | float: {flotante} | str: {cadena} | bool: {booleano}")
    gotoxy(left, 8)
    print(f"Primer elemento lista: {lista[0]} | Ultimo: {lista[-1]}")
    gotoxy(left, 9)
    print(f"Slicing lista[1:4]: {lista[1:4]}")

    wrapper = DataStructureWrapper()
    wrapper.procesar_datos(left, 11)
    input("\nPresione Enter para continuar...")


def vista_ejercicio_3():
    limpiar_pantalla()
    frame = frame_centrado(2, 92, 16)
    frame.draw()
    left = left_interno(frame)

    gotoxy(left, 4)
    print("\033[1;32m=== BLOQUE 3: OPERADORES ===\033[0m")

    a, b = 20, 4
    gotoxy(left, 6)
    print(f"a = {a}, b = {b}")
    gotoxy(left, 7)
    print(f"Suma: {a+b} | Resta: {a-b} | Mult: {a*b} | Division: {a/b}")
    gotoxy(left, 8)
    print(f"Div Entera: {a//b} | Modulo: {a%b} | Potencia: {a**b}")

    list1, list2 = [1, 2], [1, 2]
    gotoxy(left, 10)
    print(f"list1 == list2: {list1 == list2}")
    gotoxy(left, 11)
    print(f"list1 is list2: {list1 is list2}")

    x = 2 + 1 * 2 % 2 + (2 ** 1) // 2
    gotoxy(left, 13)
    print(f"Expresion compleja x = {x}")
    input("\nPresione Enter para continuar...")


def vista_ejercicio_4():
    limpiar_pantalla()
    frame = frame_centrado(2, 92, 18)
    frame.draw()
    left = left_interno(frame)

    gotoxy(left, 4)
    print("\033[1;32m=== BLOQUE 4: ENTRADA Y SALIDA ===\033[0m")

    nombre = input_con_validacion("Ingrese su nombre: ", "texto", left, 6)
    edad = input_con_validacion("Ingrese su edad: ", "numero", left, 7)
    gotoxy(left, 9)
    print(f"Hola {nombre}, veo que tienes {edad} anos")

    num1 = input_rango("Ingrese primer numero: ", -999999, 999999, left, 11)
    num2 = input_rango("Ingrese segundo numero: ", -999999, 999999, left, 12)
    gotoxy(left, 14)
    print(f"Suma: {num1 + num2} | Promedio: {(num1 + num2) / 2}")
    input("\nPresione Enter para continuar...")


def vista_ejercicio_5():
    limpiar_pantalla()
    frame = frame_centrado(2, 92, 16)
    frame.draw()
    left = left_interno(frame)

    gotoxy(left, 4)
    print("\033[1;32m=== BLOQUE 5: CONDICIONALES ===\033[0m")

    numero = input_rango("Ingrese un numero: ", -999999, 999999, left, 6)
    gotoxy(left, 8)
    print(f"El numero {numero} es: {'Par' if numero % 2 == 0 else 'Impar'}")

    nota = input_rango("Ingrese la nota (0-100): ", 0, 100, left, 10)
    if nota >= 90:
        letra = "A"
    elif nota >= 80:
        letra = "B"
    elif nota >= 70:
        letra = "C"
    else:
        letra = "D"

    gotoxy(left, 12)
    print(f"Calificacion: {letra}")
    input("\nPresione Enter para continuar...")


def vista_ejercicio_6():
    limpiar_pantalla()
    frame = frame_centrado(2, 92, 20)
    frame.draw()
    left = left_interno(frame)

    gotoxy(left, 4)
    print("\033[1;32m=== BLOQUE 6: BUCLES ===\033[0m")

    gotoxy(left, 6)
    print("Numeros del 1 al 10 con while:")
    contador = 1
    fila = 7
    while contador <= 10:
        gotoxy(left + 2, fila)
        print(contador)
        contador += 1
        fila += 1

    frutas = ["manzana", "pera", "uva"]
    gotoxy(left + 20, 6)
    print("Recorrido con enumerate:")
    for idx, fruta in enumerate(frutas):
        gotoxy(left + 22, 7 + idx)
        print(f"Indice {idx}: {fruta}")

    input("\nPresione Enter para continuar...")


def vista_ejercicio_7():
    limpiar_pantalla()
    frame = frame_centrado(2, 92, 16)
    frame.draw()
    left = left_interno(frame)

    def doble(x):
        return x * 2

    def factorial(n):
        return 1 if n == 0 else n * factorial(n - 1)

    gotoxy(left, 4)
    print("\033[1;32m=== BLOQUE 7: FUNCIONES ===\033[0m")
    gotoxy(left, 6)
    print(f"Doble de 8: {doble(8)}")
    gotoxy(left, 8)
    print(f"Suma de (10,20,30,40,50): {sum((10, 20, 30, 40, 50))}")
    gotoxy(left, 10)
    print(f"Factorial de 5: {factorial(5)}")
    input("\nPresione Enter para continuar...")


def vista_ejercicio_8():
    limpiar_pantalla()
    frame = frame_centrado(2, 92, 16)
    frame.draw()
    left = left_interno(frame)

    gotoxy(left, 4)
    print("\033[1;32m=== BLOQUE 8: LISTAS ===\033[0m")

    elementos = [25, 12, 48]
    elementos.sort()
    gotoxy(left, 6)
    print(f"Lista ordenada: {elementos}")

    muestra = [5, 3, 8, 1, 9, 3]
    gotoxy(left, 8)
    print(f"Suma: {sum(muestra)} | Max: {max(muestra)} | Min: {min(muestra)}")

    lista_origen = [1, 2, 3]
    copia = lista_origen
    copia.append(4)
    gotoxy(left, 10)
    print(f"Original despues de modificar copia: {lista_origen}")
    input("\nPresione Enter para continuar...")


def vista_ejercicio_9():
    limpiar_pantalla()
    frame = frame_centrado(2, 92, 18)
    frame.draw()
    left = left_interno(frame)

    gotoxy(left, 4)
    print("\033[1;32m=== BLOQUE 9: TUPLAS ===\033[0m")

    tupla = (10, 20, 30, 40)
    try:
        gotoxy(left, 6)
        print(f"Tupla: {tupla}. Intentando modificar...")
        tupla[0] = 99
    except TypeError as e:
        gotoxy(left, 7)
        print(f"\033[1;31mError: {e}\033[0m")

    a, b, *resto = (100, 200, 300, 400)
    gotoxy(left, 9)
    print(f"Unpacking: a={a}, b={b}, resto={resto}")

    coordenadas = [(1, 2), (3, 4), (5, 6)]
    gotoxy(left, 11)
    print("Recorrido de coordenadas:")
    fila = 12
    for x, y in coordenadas:
        gotoxy(left + 2, fila)
        print(f"({x}, {y})")
        fila += 1

    input("\nPresione Enter para continuar...")


def vista_ejercicio_10():
    limpiar_pantalla()
    frame = frame_centrado(2, 92, 18)
    frame.draw()
    left = left_interno(frame)

    gotoxy(left, 4)
    print("\033[1;32m=== BLOQUE 10: DICCIONARIOS ===\033[0m")

    persona = {"nombre": "Juan", "edad": 25, "ciudad": "Guayaquil"}
    gotoxy(left, 6)
    print(f"Acceso directo: {persona['nombre']}")
    gotoxy(left, 7)
    print(f"Acceso con get: {persona.get('ciudad')}")

    gotoxy(left, 9)
    print("Iteracion del diccionario:")
    fila = 10
    for k, v in persona.items():
        gotoxy(left + 2, fila)
        print(f"{k}: {v}")
        fila += 1

    datos = {"a": 1}
    copia = datos
    copia["b"] = 2
    gotoxy(left, 15)
    print(f"Original modificado: {datos}")
    input("\nPresione Enter para continuar...")


def vista_ejercicio_11():
    limpiar_pantalla()
    frame = frame_centrado(2, 92, 16)
    frame.draw()
    left = left_interno(frame)

    gotoxy(left, 4)
    print("\033[1;32m=== BLOQUE 11: CONJUNTOS ===\033[0m")

    A = {1, 2, 3, 4}
    B = {3, 4, 5, 6}
    gotoxy(left, 6)
    print(f"A = {A}, B = {B}")
    gotoxy(left, 7)
    print(f"Union: {A | B}")
    gotoxy(left, 8)
    print(f"Interseccion: {A & B}")
    gotoxy(left, 9)
    print(f"Diferencia (A-B): {A - B}")

    lista_repetida = [1, 2, 2, 3, 3, 3, 4]
    sin_duplicados = list(set(lista_repetida))
    gotoxy(left, 11)
    print(f"Lista sin duplicados: {sin_duplicados}")
    input("\nPresione Enter para continuar...")


def vista_ejercicio_12():
    limpiar_pantalla()
    frame = frame_centrado(2, 92, 18)
    frame.draw()
    left = left_interno(frame)

    gotoxy(left, 4)
    print("\033[1;32m=== BLOQUE 12: EXCEPCIONES ===\033[0m")

    try:
        gotoxy(left, 6)
        print("Intentando convertir 'abc' a entero...")
        int("abc")
    except ValueError as e:
        gotoxy(left, 7)
        print(f"\033[1;31mValueError: {e}\033[0m")

    lista_corta = [10, 20, 30]
    try:
        gotoxy(left, 9)
        print("Intentando acceder a lista[5]...")
        _ = lista_corta[5]
    except IndexError as e:
        gotoxy(left, 10)
        print(f"\033[1;31mIndexError: {e}\033[0m")

    try:
        gotoxy(left, 12)
        print("Intentando dividir 10/0...")
        _ = 10 / 0
    except ZeroDivisionError as e:
        gotoxy(left, 13)
        print(f"\033[1;31mZeroDivisionError: {e}\033[0m")

    input("\nPresione Enter para continuar...")


def vista_ejercicio_13():
    limpiar_pantalla()
    frame = frame_centrado(2, 92, 16)
    frame.draw()
    left = left_interno(frame)

    gotoxy(left, 4)
    print("\033[1;32m=== BLOQUE 13: DECORADORES ===\033[0m")

    gotoxy(left, 6)
    print("Decorador simulado:")
    gotoxy(left + 2, 8)
    print("Iniciando ejecucion...")
    gotoxy(left + 2, 9)
    print("Hola Daniel")

    input("\nPresione Enter para continuar...")


def vista_ejercicio_14():
    limpiar_pantalla()
    frame = frame_centrado(2, 92, 16)
    frame.draw()
    left = left_interno(frame)

    gotoxy(left, 4)
    print("\033[1;32m=== BLOQUE 14: UNPACKING ===\033[0m")

    primera, *mitad, ultima = (10, 20, 30, 40, 50)
    gotoxy(left, 6)
    print(f"primera={primera}, mitad={mitad}, ultima={ultima}")

    numeros = [2, 3, 4]
    resultado = multiplicar(*numeros)
    gotoxy(left, 8)
    print(f"multiplicar(*[2,3,4]) = {resultado}")

    dict1 = {"a": 1}
    dict2 = {"b": 2}
    combinado = {**dict1, **dict2}
    gotoxy(left, 10)
    print(f"Combinacion de diccionarios: {combinado}")
    input("\nPresione Enter para continuar...")


def vista_ejercicio_15():
    limpiar_pantalla()
    frame = frame_centrado(2, 92, 16)
    frame.draw()
    left = left_interno(frame)

    gotoxy(left, 4)
    print("\033[1;32m=== BLOQUE 15: FUNCIONES DE ORDEN SUPERIOR ===\033[0m")

    lista_map = [2, 4, 6]
    res_map = list(map(lambda x: x + 1, lista_map))
    gotoxy(left, 6)
    print(f"map(+1) de {lista_map}: {res_map}")

    lista_filter = [1, 2, 3, 4, 5]
    res_filter = list(filter(lambda x: x > 3, lista_filter))
    gotoxy(left, 8)
    print(f"filter(>3) de {lista_filter}: {res_filter}")

    lista_reduce = [1, 2, 3, 4]
    res_reduce = reduce(lambda x, y: x * y, lista_reduce)
    gotoxy(left, 10)
    print(f"reduce(*) de {lista_reduce}: {res_reduce}")
    input("\nPresione Enter para continuar...")


def vista_ejercicio_16():
    limpiar_pantalla()
    frame = frame_centrado(2, 92, 18)
    frame.draw()
    left = left_interno(frame)

    gotoxy(left, 4)
    print("\033[1;32m=== BLOQUE 16: ARCHIVOS Y JSON ===\033[0m")

    with open("archivo.txt", "w", encoding="utf-8") as f:
        f.write("Python\n")
    with open("archivo.txt", "r", encoding="utf-8") as f:
        contenido = f.read().strip()
    gotoxy(left, 6)
    print(f"Archivo leido: '{contenido}'")

    datos = {"x": 10, "y": 20}
    with open("datos.json", "w", encoding="utf-8") as f:
        json.dump(datos, f)
    with open("datos.json", "r", encoding="utf-8") as f:
        cargado = json.load(f)

    gotoxy(left, 8)
    print(f"JSON cargado: {cargado}")

    if os.path.exists("archivo.txt"):
        os.remove("archivo.txt")
    if os.path.exists("datos.json"):
        os.remove("datos.json")

    gotoxy(left, 10)
    print("Archivos temporales eliminados.")
    input("\nPresione Enter para continuar...")


def vista_ejercicio_17():
    limpiar_pantalla()
    frame = frame_centrado(2, 92, 16)
    frame.draw()
    left = left_interno(frame)

    class PromedioMixin:
        def calcular_promedio(self, notas):
            if not notas:
                return 0.0
            return sum(notas) / len(notas)

    class EstudianteConMixin(PromedioMixin):
        def __init__(self, nombre, notas):
            self.nombre = nombre
            self.notas = notas

    estudiante = EstudianteConMixin("Daniel", [8, 9, 10])
    promedio = estudiante.calcular_promedio(estudiante.notas)

    gotoxy(left, 4)
    print("\033[1;32m=== BLOQUE 17: MIXINS ===\033[0m")
    gotoxy(left, 6)
    print(f"Estudiante: {estudiante.nombre}")
    gotoxy(left, 7)
    print(f"Notas: {estudiante.notas}")
    gotoxy(left, 8)
    print(f"Promedio calculado por Mixin: {promedio:.1f}")
    input("\nPresione Enter para continuar...")


# ==================== NAVEGACION ====================

def ejecutar():
    ejercicio_actual = 0
    total_ejercicios = 18

    vistas = {
        0: vista_ejercicio_0, 1: vista_ejercicio_1, 2: vista_ejercicio_2,
        3: vista_ejercicio_3, 4: vista_ejercicio_4, 5: vista_ejercicio_5,
        6: vista_ejercicio_6, 7: vista_ejercicio_7, 8: vista_ejercicio_8,
        9: vista_ejercicio_9, 10: vista_ejercicio_10, 11: vista_ejercicio_11,
        12: vista_ejercicio_12, 13: vista_ejercicio_13, 14: vista_ejercicio_14,
        15: vista_ejercicio_15, 16: vista_ejercicio_16, 17: vista_ejercicio_17
    }

    while True:
        vistas[ejercicio_actual]()

        limpiar_pantalla()
        frame = frame_centrado(2, 92, 10, "\033[1;33m")
        frame.draw()
        left = left_interno(frame)

        gotoxy(left, 4)
        print(f"\033[1;33mNAVEGACION - EJERCICIO ACTUAL: {ejercicio_actual}\033[0m")
        gotoxy(left, 5)
        print("\033[1;33m" + "=" * 50 + "\033[0m")

        opciones = []
        if ejercicio_actual > 0:
            opciones.append("[1] Anterior")
        if ejercicio_actual < total_ejercicios - 1:
            opciones.append("[2] Siguiente")
        opciones.append("[0] Volver al Submenu")

        gotoxy(left, 6)
        print(" | ".join(opciones))
        gotoxy(left, 7)
        print("\033[1;33m" + "=" * 50 + "\033[0m")
        gotoxy(left, 8)
        seleccion = input("\033[1;36mSeleccione una opcion: \033[0m").strip()

        if seleccion == "0":
            break
        elif seleccion == "1" and ejercicio_actual > 0:
            ejercicio_actual -= 1
        elif seleccion == "2" and ejercicio_actual < total_ejercicios - 1:
            ejercicio_actual += 1
        else:
            gotoxy(left, 9)
            print("\033[1;31mError: Opcion no valida. Use 0, 1 o 2.\033[0m")
            time.sleep(1.2)