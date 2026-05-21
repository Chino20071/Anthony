# modelos/usuario.py
from core.mixins.ValidarMixin import ValidarMixin

class Usuario(ValidarMixin):
    """Clase Usuario que hereda de ValidarMixin"""
    
    def __init__(self, email: str, edad: int):
        """
        Inicializa un usuario
        
        Args:
            email: Correo electronico
            edad: Edad del usuario
        """
        self.email = email
        self.edad = edad
        self.validado = False
    
    def registrar(self) -> dict:
        """
        Registra al usuario validando sus datos
        
        Returns:
            dict: Resultado del registro
        """
        es_email_valido = self.validar_email(self.email)
        es_edad_valida = self.validar_edad(self.edad)
        
        if es_email_valido and es_edad_valida:
            self.validado = True
            return {
                "exito": True,
                "mensaje": "Usuario registrado exitosamente",
                "email_valido": es_email_valido,
                "edad_valida": es_edad_valida
            }
        else:
            self.validado = False
            return {
                "exito": False,
                "mensaje": "Error en la validacion de datos",
                "email_valido": es_email_valido,
                "edad_valida": es_edad_valida
            }