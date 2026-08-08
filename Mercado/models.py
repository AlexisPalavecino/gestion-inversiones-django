from django.db import models
import uuid

def generar_code ():
    return uuid.uuid4().hex #Devuelve un codigo exagecimal aleatorio asdas-asas-asass-aasd

# Create your models here.
class Mercado(models.Model):
    ACTIVO = (
        ("TP","Titulo Publico"), # (Valor, Descripcion)
        ("ON","Oblicagión Negociable"),
        ("FCI","Fondo común de inversión"),
        ("PF","Plazo Fijo"),
    )

    Tipo_Mercado = (
        ("Mercado","Activo ingresado a Mercado"), # (Valor, Descripcion)
        ("Invetsment","Activo ingresado a Invetsment"),
            )
    nombre = models.CharField(max_length=50)
    ticker = models.CharField(max_length=12)
    Codigo_cnv = models.CharField(max_length=10)
    fecha_de_alta = models.DateTimeField(auto_now_add=True)
    ISIN = models.CharField(max_length=15)
    code = models.CharField(max_length=32,unique="true",default=generar_code)
    activo = models.CharField(choices=ACTIVO, max_length=50)
    Tipo_Mercado = models.CharField(choices=Tipo_Mercado, max_length=12)

    def __str__(self):
        return f"Nombre: {self.nombre} - Ticker:{self.ticker} -  Activo:{self.activo}" 
    