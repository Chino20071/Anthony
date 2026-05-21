from core.pantalla import limpiar_pantalla, gotoxy, Frame
import json
import os


def vista_ejercicio_1():
    limpiar_pantalla()
    frame = Frame(2, 2, 92, 20, "\033[1;32m", centered=True)
    frame.draw()
    left = frame.start_col + 3

    gotoxy(left, 4)
    print("\033[1;32m=== BLOQUE 16 - EJERCICIO 1: PERSISTENCIA NATIVA DE TEXTO ===\033[0m")

    archivo = "salida_ejercicio1.txt"

    gotoxy(left, 6)
    print("Modos de apertura:")
    gotoxy(left + 2, 7)
    print("'w' - escritura (sobrescribe el archivo si existe)")
    gotoxy(left + 2, 8)
    print("'r' - lectura")

    try:
        gotoxy(left, 10)
        print("=== ESCRITURA ===")
        with open(archivo, "w") as f:
            f.write("Python\n")
        gotoxy(left + 2, 11)
        print(f"Se escribio 'Python' en el archivo '{archivo}'")

        gotoxy(left, 13)
        print("=== LECTURA ===")
        with open(archivo, "r") as f:
            contenido = f.read().strip()
        gotoxy(left + 2, 14)
        print(f"Contenido leido: '{contenido}'")

        gotoxy(left, 16)
        print("=== LIMPIEZA ===")
        if os.path.exists(archivo):
            os.remove(archivo)
            gotoxy(left + 2, 17)
            print(f"Archivo '{archivo}' eliminado")

    except Exception as err:
        gotoxy(left, 16)
        print(f"\033[1;31mError: {err}\033[0m")

    input("\nPresione Enter para continuar...")


def vista_ejercicio_2():
    limpiar_pantalla()
    frame = Frame(2, 2, 92, 22, "\033[1;32m", centered=True)
    frame.draw()
    left = frame.start_col + 3

    gotoxy(left, 4)
    print("\033[1;32m=== BLOQUE 16 - EJERCICIO 2: SERIALIZACION ESTRUCTURADA JSON ===\033[0m")

    archivo = "salida_ejercicio2.json"
    datos = {"x": 10, "y": 20}

    gotoxy(left, 6)
    print("JSON (JavaScript Object Notation) es un formato para intercambiar datos")
    gotoxy(left, 7)
    print("json.dump() -> serializa (guarda) un objeto Python en archivo")
    gotoxy(left, 8)
    print("json.load() -> deserializa (carga) un objeto desde archivo")

    try:
        gotoxy(left, 10)
        print("=== DATO ORIGINAL ===")
        gotoxy(left + 2, 11)
        print(f"Objeto Python: {datos} | Tipo: {type(datos)}")

        gotoxy(left, 13)
        print("=== SERIALIZACION (GUARDAR) ===")
        with open(archivo, "w") as f:
            json.dump(datos, f)
        gotoxy(left + 2, 14)
        print(f"Se guardo en '{archivo}'")

        gotoxy(left, 16)
        print("=== DESERIALIZACION (CARGAR) ===")
        with open(archivo, "r") as f:
            cargado = json.load(f)
        gotoxy(left + 2, 17)
        print(f"Objeto cargado: {cargado} | Tipo: {type(cargado)}")

        gotoxy(left, 19)
        print("=== LIMPIEZA ===")
        if os.path.exists(archivo):
            os.remove(archivo)
            gotoxy(left + 2, 20)
            print(f"Archivo '{archivo}' eliminado")

    except Exception as err:
        gotoxy(left, 16)
        print(f"\033[1;31mError: {err}\033[0m")

    input("\nPresione Enter para continuar...")


def vista_ejercicio_3():
    limpiar_pantalla()
    frame = Frame(2, 2, 92, 24, "\033[1;32m", centered=True)
    frame.draw()
    left = frame.start_col + 3

    gotoxy(left, 4)
    print("\033[1;32m=== BLOQUE 16 - EJERCICIO 3: MATRIZ DE OBJETOS JSON ===\033[0m")

    archivo = "salida_ejercicio3.json"
    usuarios = [{"nombre": "Ana", "edad": 20}, {"nombre": "Luis", "edad": 30}]

    gotoxy(left, 6)
    print("JSON permite guardar listas de objetos (estructuras anidadas)")

    try:
        gotoxy(left, 8)
        print("=== DATOS ORIGINALES ===")
        gotoxy(left + 2, 9)
        print(f"Lista de usuarios: {usuarios}")

        gotoxy(left, 11)
        print("=== SERIALIZACION (GUARDAR) ===")
        with open(archivo, "w") as f:
            json.dump(usuarios, f)
        gotoxy(left + 2, 12)
        print(f"Se guardo la lista en '{archivo}'")

        gotoxy(left, 14)
        print("=== DESERIALIZACION (CARGAR) ===")
        with open(archivo, "r") as f:
            cargados = json.load(f)

        gotoxy(left, 16)
        print("=== RECORRIDO DE LOS DATOS ===")
        for idx, usr in enumerate(cargados):
            gotoxy(left + 2, 18 + idx)
            print(f"Usuario [{idx}] -> Nombre: {usr['nombre']:<6} | Edad: {usr['edad']} anos")

        gotoxy(left, 21)
        print("=== LIMPIEZA ===")
        if os.path.exists(archivo):
            os.remove(archivo)
            gotoxy(left + 2, 22)
            print(f"Archivo '{archivo}' eliminado")

    except Exception as err:
        gotoxy(left, 16)
        print(f"\033[1;31mError: {err}\033[0m")

    input("\nPresione Enter para continuar...")