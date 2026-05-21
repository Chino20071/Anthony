# core/mixins/average_mixin.py
class AverageMixin:
    """Mixin para calcular promedios"""
    
    def calculate_average(self, number_list):
        """
        Calcula el promedio de una lista de numeros
        
        Args:
            number_list: Lista de numeros (enteros o flotantes)
            
        Returns:
            float: Promedio de los numeros, o 0.0 si la lista esta vacia
        """
        if not number_list:
            print("[AverageMixin] La lista esta vacia.")
            return 0.0
        
        calculated_average = sum(number_list) / len(number_list)
        print(f"[AverageMixin] Promedio calculado: {calculated_average}")
        return calculated_average