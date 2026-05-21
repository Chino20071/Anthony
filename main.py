import importlib
import sys
import os

sys.path.append(os.path.abspath(os.path.dirname(__file__)))

from core.mixins.AverageMixin import AverageMixin
from core.mixins.ExportMixin import ExportMixin
from core.mixins.ValidarMixin import ValidarMixin
from core.menu import Menu
from core.pantalla import gotoxy


class MainApp(AverageMixin, ExportMixin, ValidarMixin):
    def __init__(self):
        super().__init__()

    def start(self):
        system_menu = Menu()
        system_menu.desplegar()

    def input_integer_quality(self, message, min_value, max_value, x=5, y=10):
        while True:
            gotoxy(x, y)
            print(" " * 60, end="")
            gotoxy(x, y)

            user_input = input(f"{message} ({min_value}-{max_value}): ").strip()

            es_numero = True
            if not user_input:
                es_numero = False
            else:
                for i, c in enumerate(user_input):
                    if i == 0 and c == "-":
                        continue
                    if not c.isdigit():
                        es_numero = False
                        break

            if es_numero:
                current_value = int(user_input)
                if min_value <= current_value <= max_value:
                    return current_value

            gotoxy(x, y + 1)
            print(f"\033[1;31mError: Ingrese un numero entre {min_value} y {max_value}.\033[0m")

    def input_text_quality(self, message, x=5, y=10):
        while True:
            gotoxy(x, y)
            print(" " * 60, end="")
            gotoxy(x, y)

            user_input = input(f"{message}: ").strip()

            if not user_input:
                gotoxy(x, y + 1)
                print("\033[1;31mError: No puede estar vacio.\033[0m")
                continue

            solo_letras = True
            for c in user_input:
                if not (c.isalpha() or c.isspace() or c == "ñ" or c == "Ñ"):
                    solo_letras = False
                    break

            if solo_letras:
                return user_input

            gotoxy(x, y + 1)
            print("\033[1;31mError: Solo se permiten letras y espacios.\033[0m")


app_instance = MainApp()


def manage_exercise(block_number: int, exercise_number: int):
    try:
        module_name = f"blocks.Ejercicios_IA.ejercicio{exercise_number}"
        target_module = importlib.import_module(module_name)
        target_module.ejecutar()
    except ModuleNotFoundError:
        print(f"\n\033[1;31mError critico: No se encontro el modulo '{module_name}'.\033[0m")
    except Exception as error:
        print(f"\n\033[1;31mError en ejecucion del modulo: {error}\033[0m")


if __name__ == "__main__":
    app_instance.start()