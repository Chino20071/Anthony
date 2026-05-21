import importlib
from core.pantalla import gotoxy, limpiar_pantalla, Frame


class Menu:
    def __init__(self, app_instance=None):
        self.app = app_instance
        self.options = {str(i): f"Bloque {i}" for i in range(0, 18)}
        self.options["18"] = "Ejercicios_IA"
        self.options["19"] = "Salir"

    def display_master_ai_block(self):
        while True:
            limpiar_pantalla()
            sub_frame = Frame(2, 1, 70, 22, "\033[1;35m", centered=True)
            sub_frame.draw()

            left = sub_frame.start_col + 3
            right = sub_frame.start_col + 36

            gotoxy(sub_frame.start_col + 8, 3)
            print("\033[1;35m=== SUBMENU: EJERCICIOS IA (0-17) ===\033[0m")
            gotoxy(sub_frame.start_col + 10, 4)
            print("\033[1;35m" + "-" * 40 + "\033[0m")

            for i in range(0, 9):
                gotoxy(left, 6 + i)
                print(f"[{i:2d}] Ejercicio {i}")

            for i in range(10, 18):
                gotoxy(right, 6 + (i - 10))
                print(f"[{i:2d}] Ejercicio {i}")

            gotoxy(left, 17)
            print("\033[1;33m" + "-" * 40 + "\033[0m")
            gotoxy(left, 18)
            print("[0] Regresar al Menu Principal")

            gotoxy(left, 20)
            if self.app:
                opcion = self.app.input_integer_quality(
                    "Seleccione un ejercicio (0-17)", 0, 17, x=left, y=20
                )
            else:
                opcion = input("Seleccione un ejercicio (0-17): ").strip()
                opcion = int(opcion) if opcion.isdigit() else None

            if opcion == 0 or opcion is None:
                break

            if 0 <= opcion <= 17:
                self.ejecutar_ejercicio_ia(opcion)

    def ejecutar_ejercicio_ia(self, ejercicio_numero: int):
        try:
            module_name = "blocks.block_ia_completo"
            module = importlib.import_module(module_name)
            importlib.reload(module)

            funciones = {
                0: getattr(module, "vista_ejercicio_0", None),
                1: getattr(module, "vista_ejercicio_1", None),
                2: getattr(module, "vista_ejercicio_2", None),
                3: getattr(module, "vista_ejercicio_3", None),
                4: getattr(module, "vista_ejercicio_4", None),
                5: getattr(module, "vista_ejercicio_5", None),
                6: getattr(module, "vista_ejercicio_6", None),
                7: getattr(module, "vista_ejercicio_7", None),
                8: getattr(module, "vista_ejercicio_8", None),
                9: getattr(module, "vista_ejercicio_9", None),
                10: getattr(module, "vista_ejercicio_10", None),
                11: getattr(module, "vista_ejercicio_11", None),
                12: getattr(module, "vista_ejercicio_12", None),
                13: getattr(module, "vista_ejercicio_13", None),
                14: getattr(module, "vista_ejercicio_14", None),
                15: getattr(module, "vista_ejercicio_15", None),
                16: getattr(module, "vista_ejercicio_16", None),
                17: getattr(module, "vista_ejercicio_17", None),
            }

            funcion_ejercicio = funciones.get(ejercicio_numero)

            if funcion_ejercicio:
                funcion_ejercicio()
            else:
                limpiar_pantalla()
                frame = Frame(2, 2, 75, 10, "\033[1;31m", centered=True)
                frame.draw()
                gotoxy(frame.start_col + 3, 4)
                print(f"\033[1;31mError: No se encontró el ejercicio {ejercicio_numero}\033[0m")
                input("\nPresione Enter para continuar...")

        except ModuleNotFoundError:
            limpiar_pantalla()
            frame = Frame(2, 2, 75, 10, "\033[1;31m", centered=True)
            frame.draw()
            gotoxy(frame.start_col + 3, 4)
            print("\033[1;31mError: No se encontro el modulo block_ia_completo\033[0m")
            input("\nPresione Enter para continuar...")

        except Exception as e:
            limpiar_pantalla()
            frame = Frame(2, 2, 75, 10, "\033[1;31m", centered=True)
            frame.draw()
            gotoxy(frame.start_col + 3, 4)
            print(f"\033[1;31mError al ejecutar: {e}\033[0m")
            input("\nPresione Enter para continuar...")

    def display_generic_submenu(self, block_number: int):
        while True:
            limpiar_pantalla()
            sub_frame = Frame(2, 1, 50, 14, "\033[1;35m", centered=True)
            sub_frame.draw()

            left = sub_frame.start_col + 3

            gotoxy(left, 3)
            print(f"\033[1;35m=== SUBMENU: BLOQUE {block_number} ===\033[0m")
            gotoxy(left, 5)
            print("[1] Ejercicio 1")
            gotoxy(left, 6)
            print("[2] Ejercicio 2")
            gotoxy(left, 7)
            print("[3] Ejercicio 3")
            gotoxy(left, 9)
            print("[0] Regresar al Menu Principal")

            gotoxy(left, 11)
            if self.app:
                opcion = self.app.input_integer_quality("Seleccione un ejercicio", 0, 3, x=left, y=11)
            else:
                opcion = input("Seleccione un ejercicio (0-3): ").strip()
                opcion = int(opcion) if opcion.isdigit() else None

            if opcion == 0 or opcion is None:
                break

            if 1 <= opcion <= 3:
                self.ejecutar_ciclo_ejercicios(block_number, opcion)

    def ejecutar_ciclo_ejercicios(self, block_number: int, start_exercise: int):
        current_exercise = start_exercise

        bloque_funciones = None
        try:
            bloque_module_name = f"blocks.block_{block_number}"
            bloque_module = importlib.import_module(bloque_module_name)
            importlib.reload(bloque_module)
            bloque_funciones = bloque_module
        except ImportError:
            bloque_funciones = None

        while current_exercise in [1, 2, 3]:
            limpiar_pantalla()
            frame = Frame(2, 1, 78, 22, "\033[1;32m", centered=True)
            frame.draw()

            left = frame.start_col + 3

            gotoxy(left, 3)
            print(f"\033[1;32m=== BLOQUE {block_number} - EJERCICIO {current_exercise} ===\033[0m")
            gotoxy(left, 4)
            print("\033[1;32m" + "=" * 40 + "\033[0m")

            funcion_ejercicio = None
            if bloque_funciones:
                func_name = f"vista_ejercicio_{current_exercise}"
                if hasattr(bloque_funciones, func_name):
                    funcion_ejercicio = getattr(bloque_funciones, func_name)

            if funcion_ejercicio is None:
                module_name = f"blocks.block_{block_number}.ejercicio{current_exercise}"
                try:
                    module = importlib.import_module(module_name)
                    importlib.reload(module)
                    funcion_ejercicio = getattr(module, "ejecutar", None)
                except ModuleNotFoundError:
                    pass

            if funcion_ejercicio:
                try:
                    funcion_ejercicio()
                except Exception as e:
                    gotoxy(left, 10)
                    print(f"\033[1;31m[!] Error al ejecutar: {e}\033[0m")
                    input("\nPresione Enter para continuar...")
            else:
                gotoxy(left, 10)
                print(f"\033[1;31m[!] Error: No se encontró el ejercicio {current_exercise}\033[0m")
                gotoxy(left, 12)
                input("Presione Enter para continuar...")
                break

            gotoxy(left, 18)
            print("\033[1;36m" + "-" * 50 + "\033[0m")

            command = None
            if current_exercise == 1:
                gotoxy(left, 19)
                print("[1] Siguiente Ejercicio | [0] Volver al Submenu")
                nav = self.app.input_integer_quality("", 0, 1, x=left, y=20) if self.app else input("Seleccione: ").strip()
                command = "siguiente" if str(nav) == "1" else "menu"

            elif current_exercise == 2:
                gotoxy(left, 19)
                print("[1] Anterior | [2] Siguiente | [0] Volver al Submenu")
                nav = self.app.input_integer_quality("", 0, 2, x=left, y=20) if self.app else input("Seleccione: ").strip()
                if str(nav) == "1":
                    command = "anterior"
                elif str(nav) == "2":
                    command = "siguiente"
                else:
                    command = "menu"

            elif current_exercise == 3:
                gotoxy(left, 19)
                print("[1] Anterior Ejercicio | [0] Volver al Submenu")
                nav = self.app.input_integer_quality("", 0, 1, x=left, y=20) if self.app else input("Seleccione: ").strip()
                command = "anterior" if str(nav) == "1" else "menu"

            if command == "siguiente" and current_exercise < 3:
                current_exercise += 1
            elif command == "anterior" and current_exercise > 1:
                current_exercise -= 1
            elif command == "menu":
                break

    def determine_option(self, selection: str) -> bool:
        if selection == "19":
            limpiar_pantalla()
            frame = Frame(2, 2, 60, 8, "\033[1;31m", centered=True)
            frame.draw()
            gotoxy(frame.start_col + 8, 5)
            print("\033[1;31mCerrando Sistema...\033[0m")
            return False
        elif selection == "18":
            self.display_master_ai_block()
        elif selection in self.options:
            self.display_generic_submenu(int(selection))
        return True

    def desplegar(self):
        while True:
            limpiar_pantalla()
            menu_frame = Frame(2, 1, 60, 20, "\033[1;36m", centered=True)
            menu_frame.draw()

            left = menu_frame.start_col + 3
            right = menu_frame.start_col + 32

            gotoxy(menu_frame.start_col + 6, 3)
            print("\033[1;33m=== MENU PRINCIPAL: SELECCION DE BLOQUES ===\033[0m")
            gotoxy(menu_frame.start_col + 4, 4)
            print("\033[1;36m" + "-" * 50 + "\033[0m")

            for i in range(0, 9):
                gotoxy(left, 5 + i)
                print(f"[{i:2d}] Abrir Bloque {i}")
                gotoxy(right, 5 + i)
                print(f"[{i+9:2d}] Abrir Bloque {i+9}")

            gotoxy(left, 16)
            print("\033[1;35m[18] IR A EJERCICIOS IA\033[0m")
            gotoxy(left, 17)
            print("\033[1;31m[19] SALIR DEL SISTEMA\033[0m")

            gotoxy(left, 19)
            if self.app:
                user_selection = self.app.input_integer_quality("Seleccione una opcion", 0, 19, x=left, y=19)
                user_selection = str(user_selection)
            else:
                user_selection = input("Seleccione una opcion (0-19): ").strip()

            if not self.determine_option(user_selection):
                break