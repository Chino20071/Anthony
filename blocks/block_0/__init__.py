from core.pantalla import limpiar_pantalla, gotoxy, Frame


class Persona:
    def __init__(self, nombre: str, edad: int):
        if not nombre or not nombre.strip():
            raise ValueError("Error: El nombre no puede estar vacío.")
        if edad < 0 or edad > 130:
            raise ValueError("Error: La edad debe estar entre 0 y 130 años.")
        self.nombre = nombre
        self.edad = edad


def vista_ejercicio_1():
    limpiar_pantalla()
    frame = Frame(2, 2, 85, 16, "\033[1;32m", centered=True)
    frame.draw()
    left = frame.start_col + 3

    gotoxy(left, 4)
    print("\033[1;32m=== BLOQUE 0 - EJERCICIO 1: MODELADO DE BIBLIOTECA ===\033[0m")

    clases = ["Libro", "Usuario", "Prestamo", "Autor", "Categoria"]

    gotoxy(left, 7)
    print("Clases identificadas:")

    for idx, cls in enumerate(clases, 1):
        gotoxy(left + 2, 8 + idx)
        print(f"{idx}. {cls}")

    input("\nPresione Enter para continuar...")


def vista_ejercicio_2():
    limpiar_pantalla()
    frame = Frame(2, 2, 85, 16, "\033[1;32m", centered=True)
    frame.draw()
    left = frame.start_col + 3

    gotoxy(left, 4)
    print("\033[1;32m=== BLOQUE 0 - EJERCICIO 2: CLASE PERSONA E INSTANCIAS ===\033[0m")

    try:
        p1 = Persona("Daniel Ramirez", 20)
        p2 = Persona("Ana Narvaez", 25)
        p3 = Persona("Carlos Mendoza", 32)

        gotoxy(left, 7)
        print(f"Objeto 1 -> Nombre: {p1.nombre:<15} | Edad: {p1.edad} años")
        gotoxy(left, 8)
        print(f"Objeto 2 -> Nombre: {p2.nombre:<15} | Edad: {p2.edad} años")
        gotoxy(left, 9)
        print(f"Objeto 3 -> Nombre: {p3.nombre:<15} | Edad: {p3.edad} años")

    except ValueError as err:
        gotoxy(left, 7)
        print(f"\033[1;31m{err}\033[0m")

    input("\nPresione Enter para continuar...")


def vista_ejercicio_3():
    limpiar_pantalla()
    frame = Frame(2, 2, 85, 16, "\033[1;32m", centered=True)
    frame.draw()
    left = frame.start_col + 3

    gotoxy(left, 4)
    print("\033[1;32m=== BLOQUE 0 - EJERCICIO 3: DIFERENCIA CLASE Y OBJETO ===\033[0m")

    gotoxy(left, 7)
    print("Una clase es el plano o molde teórico que define atributos y comportamientos.")
    gotoxy(left, 8)
    print("Un objeto es una instancia concreta creada a partir de esa clase, que existe en memoria.")
    gotoxy(left, 10)
    print("Ejemplo: La clase 'Persona' es el plano; 'Daniel', con 20 años, es un objeto.")

    input("\nPresione Enter para continuar...")