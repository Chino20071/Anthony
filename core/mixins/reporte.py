# modelos/reporte.py
from core.mixins.ExportMixin import ExportMixin

class Reporte(ExportMixin):
    def __init__(self, datos: dict):
        self.datos = datos

    def generar_reporte_json(self, nombre_archivo="file/reporte.json"):
        return self.export_json(self.datos, nombre_archivo)

    def generar_reporte_csv(self, nombre_archivo="file/reporte.csv"):
        return self.export_csv(self.datos, nombre_archivo)