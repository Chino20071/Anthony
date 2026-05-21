from core.pantalla import limpiar_pantalla, gotoxy, Frame
from typing import List, Dict, Any


class Producto:
    def __init__(self, codigo: str, nombre: str, precio: float):
        if not codigo or not codigo.strip():
            raise ValueError("Error: El código no puede estar vacío.")
        if not nombre or not nombre.strip():
            raise ValueError("Error: El nombre no puede estar vacío.")
        if precio < 0:
            raise ValueError("Error: El precio no puede ser negativo.")
        self.codigo = codigo
        self.nombre = nombre
        self.precio = precio


class Estudiante:
    def __init__(self, nombre: str, notas=None):
        if not nombre or not nombre.strip():
            raise ValueError("Error: El nombre es requerido.")
        self.nombre = nombre
        self.notas = [] if notas is None else list(notas)

    @classmethod
    def desde_diccionario(cls, datos: dict):
        if not isinstance(datos, dict):
            raise TypeError("Error: Se requiere un diccionario válido.")
        return cls(nombre=datos.get("nombre", ""), notas=datos.get("notas", None))


class DemostracionTipos:
    """Clase para demostrar el ejercicio 3 del Bloque 2"""
    def __init__(self):
        self.texto: str = "Python Programming"
        self.lista_numeros: List[int] = [10, 20, 30, 40, 50]
        self.diccionario_persona: Dict[str, Any] = {
            "nombre": "Carlos Mendoza",
            "edad": 32,
            "ciudad": "Guayaquil"
        }

    def mostrar_info(self):
        primer_caracter = self.texto[0]
        ultimo_elemento = self.lista_numeros[-1]
        nombre_persona = self.diccionario_persona.get("nombre", "No encontrado")
        return primer_caracter, ultimo_elemento, nombre_persona


def vista_ejercicio_1():
    limpiar_pantalla()
    frame = Frame(2, 2, 90, 20, "\033[1;32m", centered=True)
    frame.draw()
    left = frame.start_col + 3

    gotoxy(left, 4)
    print("\033[1;32m=== BLOQUE 2 - EJERCICIO 1: TIPOS DE DATOS SIMPLES Y COMPLEJOS ===\033[0m")

    entero: int = 19
    flotante: float = 3.14
    cadena: str = "Hola Python"
    booleano: bool = True
    nulo = None
    lista: List[Any] = [1, 2, 3, "python", True]
    tupla: tuple = (1, "hello", 3.14)
    diccionario: Dict[str, Any] = {"nombre": "Juan", "edad": 25}
    conjunto: set = {1, 2, 3, 4, 5}

    gotoxy(left, 6)
    print("=== TIPOS SIMPLES ===")
    gotoxy(left + 2, 7)
    print(f"int: {entero} (entero)")
    gotoxy(left + 2, 8)
    print(f"float: {flotante} (decimal)")
    gotoxy(left + 2, 9)
    print(f"str: '{cadena}' (cadena de texto)")
    gotoxy(left + 2, 10)
    print(f"bool: {booleano} (verdadero/falso)")
    gotoxy(left + 2, 11)
    print(f"None: {nulo} (ausencia de valor)")

    gotoxy(left, 13)
    print("=== TIPOS COMPLEJOS ===")
    gotoxy(left + 2, 14)
    print(f"list: {lista} (ordenada y mutable)")
    gotoxy(left + 2, 15)
    print(f"tuple: {tupla} (inmutable)")
    gotoxy(left + 2, 16)
    print(f"dict: {diccionario} (clave-valor)")
    gotoxy(left + 2, 17)
    print(f"set: {conjunto} (elementos únicos)")

    input("\nPresione Enter para continuar...")


def vista_ejercicio_2():
    limpiar_pantalla()
    frame = Frame(2, 2, 90, 16, "\033[1;32m", centered=True)
    frame.draw()
    left = frame.start_col + 3

    gotoxy(left, 4)
    print("\033[1;32m=== BLOQUE 2 - EJERCICIO 2: LISTAS Y ACCESO POR ÍNDICE/SLICING ===\033[0m")

    lista_elementos = [100, 200, 300, 400, 500]

    gotoxy(left, 6)
    print(f"Lista original: {lista_elementos}")
    gotoxy(left, 8)
    print("=== ACCESO POR ÍNDICE ===")
    gotoxy(left + 2, 9)
    print(f"Primer elemento (lista[0]): {lista_elementos[0]}")
    gotoxy(left + 2, 10)
    print(f"Último elemento (lista[-1]): {lista_elementos[-1]}")
    gotoxy(left + 2, 11)
    print(f"Tercer elemento (lista[2]): {lista_elementos[2]}")

    gotoxy(left, 13)
    print("=== SLICING (REBANADO) ===")
    gotoxy(left + 2, 14)
    print(f"lista[1:4] -> elementos índice 1 a 3: {lista_elementos[1:4]}")
    gotoxy(left + 2, 15)
    print(f"lista[:3] -> primeros 3 elementos: {lista_elementos[:3]}")
    gotoxy(left + 2, 16)
    print(f"lista[-2:] -> últimos 2 elementos: {lista_elementos[-2:]}")

    input("\nPresione Enter para continuar...")


def vista_ejercicio_3():
    limpiar_pantalla()
    frame = Frame(2, 2, 90, 16, "\033[1;32m", centered=True)
    frame.draw()
    left = frame.start_col + 3

    gotoxy(left, 4)
    print("\033[1;32m=== BLOQUE 2 - EJERCICIO 3: CLASE CON STR, LIST Y DICT ===\033[0m")

    demo = DemostracionTipos()

    gotoxy(left, 6)
    print("Dentro de la clase DemostracionTipos se declararon:")
    gotoxy(left + 2, 7)
    print(f"texto (str): '{demo.texto}'")
    gotoxy(left + 2, 8)
    print(f"lista_numeros (list): {demo.lista_numeros}")
    gotoxy(left + 2, 9)
    print(f"diccionario_persona (dict): {demo.diccionario_persona}")

    primer_char, ultimo_elem, nombre_valor = demo.mostrar_info()

    gotoxy(left, 11)
    print("=== RESULTADOS DEL MÉTODO mostrar_info() ===")
    gotoxy(left + 2, 12)
    print(f"Primer carácter del texto (texto[0]): '{primer_char}'")
    gotoxy(left + 2, 13)
    print(f"Último elemento de la lista (lista[-1]): {ultimo_elem}")
    gotoxy(left + 2, 14)
    print(f"Valor de la clave 'nombre' del dict: '{nombre_valor}'")

    gotoxy(left, 16)
    print("Nota: El slicing y acceso por índice funcionan igual en strings y listas.")

    input("\nPresione Enter para continuar...")