from core.pantalla import limpiar_pantalla, gotoxy, Frame


class Producto:
    def __init__(self, codigo: str, nombre: str, precio: float):
        if not codigo or not codigo.strip():
            raise ValueError("Error: El código del producto no puede estar vacío.")
        if not nombre or not nombre.strip():
            raise ValueError("Error: El nombre del producto no puede estar vacío.")
        if precio < 0:
            raise ValueError("Error: El precio no puede ser negativo.")
        self.codigo = codigo
        self.nombre = nombre
        self.precio = precio


class Estudiante:
    def __init__(self, nombre: str, notas=None):
        if not nombre or not nombre.strip():
            raise ValueError("Error: El nombre del estudiante es requerido.")
        self.nombre = nombre
        self.notas = [] if notas is None else list(notas)

    @classmethod
    def desde_diccionario(cls, datos: dict):
        """Alternative constructor: creates an Estudiante from a dictionary"""
        if not isinstance(datos, dict):
            raise TypeError("Error: Se requiere un diccionario válido para crear el estudiante.")
        return cls(nombre=datos.get("nombre", ""), notas=datos.get("notas", None))


def vista_ejercicio_1():
    limpiar_pantalla()
    frame = Frame(2, 2, 85, 16, "\033[1;32m", centered=True)
    frame.draw()
    left = frame.start_col + 3

    gotoxy(left, 4)
    print("\033[1;32m=== BLOQUE 1 - EJERCICIO 1: CLASE PRODUCTO CON VALIDACIÓN ===\033[0m")

    try:
        prod1 = Producto("P001", "Laptop Gamer", 900.00)
        prod2 = Producto("P002", "Mouse Óptico", 25.50)

        gotoxy(left, 7)
        print(f"Producto 1 -> Cód: {prod1.codigo} | Nom: {prod1.nombre:<12} | Precio: ${prod1.precio:.2f}")
        gotoxy(left, 8)
        print(f"Producto 2 -> Cód: {prod2.codigo} | Nom: {prod2.nombre:<12} | Precio: ${prod2.precio:.2f}")

        gotoxy(left, 10)
        print("Prueba de validación con precio negativo (-10):")
        prod_error = Producto("P003", "Teclado", -10.00)

    except ValueError as err:
        gotoxy(left, 11)
        print(f"\033[1;31m{err}\033[0m")

    gotoxy(left, 13)
    print("Explicación: El constructor __init__ valida los datos antes de crear el objeto.")
    input("\nPresione Enter para continuar...")


def vista_ejercicio_2():
    limpiar_pantalla()
    frame = Frame(2, 2, 85, 18, "\033[1;32m", centered=True)
    frame.draw()
    left = frame.start_col + 3

    gotoxy(left, 4)
    print("\033[1;32m=== BLOQUE 1 - EJERCICIO 2: ESTUDIANTE Y CONSTRUCTOR ALTERNATIVO ===\033[0m")

    try:
        est1 = Estudiante("Daniel Ramirez")
        gotoxy(left, 6)
        print(f"Estudiante sin notas iniciales -> Nombre: {est1.nombre} | Notas: {est1.notas}")

        gotoxy(left, 7)
        print("(El constructor usó notas=None, iniciando lista vacía automáticamente)")

        diccionario = {"nombre": "Ana Narváez", "notas": [9.5, 10.0, 8.0]}
        est2 = Estudiante.desde_diccionario(diccionario)

        gotoxy(left, 10)
        print("Estudiante creado desde diccionario (@classmethod desde_diccionario):")
        gotoxy(left, 11)
        print(f"Nombre: {est2.nombre} | Registro de notas: {est2.notas}")

        gotoxy(left, 13)
        print("Nota: Si no se pasan notas al constructor, self.notas = [] (lista vacía)")

    except (ValueError, TypeError) as err:
        gotoxy(left, 15)
        print(f"\033[1;31m{err}\033[0m")

    input("\nPresione Enter para continuar...")


def vista_ejercicio_3():
    limpiar_pantalla()
    frame = Frame(2, 2, 85, 14, "\033[1;32m", centered=True)
    frame.draw()
    left = frame.start_col + 3

    gotoxy(left, 4)
    print("\033[1;32m=== BLOQUE 1 - EJERCICIO 3: RESUMEN DEL CONSTRUCTOR ===\033[0m")
    gotoxy(left, 6)
    print("El constructor __init__ es un método especial que se ejecuta automáticamente")
    gotoxy(left, 7)
    print("al crear un objeto. Utiliza 'self' para guardar atributos en la instancia.")
    gotoxy(left, 9)
    print("Características importantes:")
    gotoxy(left + 2, 10)
    print("✓ Se ejecuta automáticamente al instanciar (objeto = Clase(...))")
    gotoxy(left + 2, 11)
    print("✓ Puede validar datos y lanzar excepciones si son inválidos")
    gotoxy(left + 2, 12)
    print("✓ Puede tener parámetros por defecto (ej: notas=None)")
    gotoxy(left + 2, 13)
    print("✓ Se puede crear @classmethod como constructores alternativos")

    input("\nPresione Enter para continuar...")