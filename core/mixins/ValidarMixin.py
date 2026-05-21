import os
import json


class ExportarMixin:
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
# core/mixins/validar_mixin.py
class ValidarMixin:
    """Mixin para validar datos"""

    def validar_email(self, correo: str) -> bool:
        return "@" in correo and ".com" in correo

    def validar_edad(self, edad: int) -> bool:
        return edad >= 18