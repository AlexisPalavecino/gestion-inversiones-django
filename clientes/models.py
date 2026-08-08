from django.db import models
from Mercado.models import generar_code

class Clientes(models.Model):
    nombre = models.CharField(max_length=50)
    apellido = models.CharField(max_length=50)
    dni = models.CharField(max_length=12)
    cuit =models.CharField(max_length=20)
    telefono=models.CharField(max_length=20)
    code = models.CharField(max_length=32,unique="true",default=generar_code)

    def __str__(self):
        return f"clientes: {self.nombre}, {self.apellido}, {self.dni}, {self.cuit}"
# Create your models here.
