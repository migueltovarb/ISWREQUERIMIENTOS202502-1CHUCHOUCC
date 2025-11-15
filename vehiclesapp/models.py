from django.db import models

class Vehicle(models.Model):
    COLORLIST=(
        ('1','ROJO'),
        ('2','AZUL'),
        ('3','VERDE'),
    )
    placa=models.CharField(max_length=6)
    marca=models.CharField(max_length=10)
    color_vehiculo=models.CharField('color_vehiculo', max_length=1, choices=COLORLIST, default='1')  # ← Agregué default='1'
    modelo=models.IntegerField()
    
    def __str__(self):
        return f"{self.placa} - {self.marca}"