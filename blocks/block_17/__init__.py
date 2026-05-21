from core.pantalla import limpiar_pantalla, gotoxy, Frame
import os
import json


class PromedioMixin:
    """Mixin que proporciona funcionalidad para calcular promedios"""
    def calcular_promedio(self, notas: list) -> float:
        if not notas:
            return 0.0
        return sum(notas) / len(notas)


class ValidacionMixin:
    """Mixin que proporciona funcionalidades de validacion"""
    def validar_email(self, correo: str) -> bool:
        return "@" in correo and ".com" in correo

    def validar_edad(self, edad: int) -> bool:
        return edad >= 18


class ExportarMixin:
    """Mixin que proporciona funcionalidades de exportacion"""

    def exportar_json(self, datos, filepath: str = "") -> str:
        json_string = json.dumps(datos, indent=4, ensure_ascii=False)

        if filepath:
            carpeta = os.path.dirname(filepath)
            if carpeta:
                os.makedirs(carpeta, exist_ok=True)

            with open(filepath, "w", encoding="utf-8") as f:
                f.write(json_string)

        return json_string

    def exportar_csv(self, datos, filepath: str = "") -> str:
        if not datos:
            return ""

        headers = list(datos.keys())
        values = [str(v) for v in datos.values()]
        csv_string = ",".join(headers) + "\n" + ",".join(values)

        if filepath:
            carpeta = os.path.dirname(filepath)
            if carpeta:
                os.makedirs(carpeta, exist_ok=True)

            with open(filepath, "w", encoding="utf-8") as f:
                f.write(csv_string)

        return csv_string


class Estudiante(PromedioMixin):
    """Clase Estudiante que hereda de PromedioMixin"""
    def __init__(self, nombre: str, notas: list):
        self.nombre = nombre
        self.notas = notas


class Usuario(ValidacionMixin):
    """Clase Usuario que hereda de ValidacionMixin"""
    def __init__(self, email: str, edad: int):
        self.email = email
        self.edad = edad


class Reporte(ExportarMixin):
    """Clase Reporte que hereda de ExportarMixin"""
    def __init__(self, datos_ventas: dict):
        self.datos = datos_ventas


def vista_ejercicio_3():
    limpiar_pantalla()
    frame = Frame(2, 2, 92, 24, "\033[1;32m", centered=True)
    frame.draw()
    left = frame.start_col + 3

    gotoxy(left, 4)
    print("\033[1;32m=== BLOQUE 17 - EJERCICIO 3: EXPORTAR_MIXIN ===\033[0m")

    gotoxy(left, 6)
    print("ExportarMixin -> contiene metodos de exportacion:")
    gotoxy(left + 2, 7)
    print("- exportar_json(datos): convierte dict a formato JSON")
    gotoxy(left + 2, 8)
    print("- exportar_csv(datos): convierte dict a formato CSV")

    rep = Reporte({"enero": 1500, "febrero": 2300, "marzo": 1800})

    gotoxy(left, 10)
    print("=== DATOS DEL REPORTE ===")
    gotoxy(left + 2, 11)
    print(f"Datos de ventas: {rep.datos}")

    json_exportado = rep.exportar_json(rep.datos, "file/reporte_productos.json")
    csv_exportado = rep.exportar_csv(rep.datos, "file/reporte_productos.csv")

    gotoxy(left, 13)
    print("=== EXPORTACION EN FORMATO JSON ===")
    gotoxy(left + 2, 14)
    print(json_exportado)

    gotoxy(left, 16)
    print("=== EXPORTACION EN FORMATO CSV ===")
    gotoxy(left + 2, 17)
    print("Formato CSV: primera fila = claves, segunda fila = valores")
    gotoxy(left + 2, 18)
    print(f"Linea 1 (claves): {csv_exportado.split(chr(10))[0]}")
    gotoxy(left + 2, 19)
    print(f"Linea 2 (valores): {csv_exportado.split(chr(10))[1]}")

    gotoxy(left, 21)
    print("Explicacion: Reporte hereda de ExportarMixin y usa sus metodos")
    gotoxy(left + 2, 22)
    print("Archivos guardados con exito en la carpeta 'file'")

    input("\nPresione Enter para continuar...")