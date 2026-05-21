import os
import json


class ExportMixin:
    """Mixin que proporciona funcionalidades de exportacion"""

    def export_json(self, data, filepath: str = "") -> str:
        json_string = json.dumps(data, indent=4, ensure_ascii=False)

        if filepath:
            carpeta = os.path.dirname(filepath)
            if carpeta:
                os.makedirs(carpeta, exist_ok=True)

            with open(filepath, "w", encoding="utf-8") as f:
                f.write(json_string)

        return json_string

    def export_csv(self, data, filepath: str = "") -> str:
        if not data:
            return ""

        headers = list(data.keys())
        values = [str(v) for v in data.values()]
        csv_string = ",".join(headers) + "\n" + ",".join(values)

        if filepath:
            carpeta = os.path.dirname(filepath)
            if carpeta:
                os.makedirs(carpeta, exist_ok=True)

            with open(filepath, "w", encoding="utf-8") as f:
                f.write(csv_string)

        return csv_string