# modelos/estudiante.py
from core.mixins.AverageMixin import AverageMixin

class Estudiante(AverageMixin):
    """Clase Estudiante que hereda de AverageMixin"""
    
    def __init__(self, nombre: str, notas: list):
        """
        Inicializa un estudiante
        
        Args:
            nombre: Nombre del estudiante
            notas: Lista de calificaciones
        """
        self.nombre = nombre
        self.notas = notas
    
    def mostrar_promedio(self) -> float:
        """
        Muestra y calcula el promedio del estudiante
        
        Returns:
            float: Promedio calculado
        """
        print(f"Estudiante: {self.nombre}")
        print(f"Notas: {self.notas}")
        promedio = self.calculate_average(self.notas)
        return promedio