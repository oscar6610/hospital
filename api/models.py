from django.db import models

# Create your models here.

from django.db import models
from django.contrib.auth.models import User

class Doctor(models.Model):
    nombre = models.CharField(max_length=100)
    especialidad = models.CharField(max_length=100)
    telefono = models.CharField(max_length=15, null=True, blank=True)
    correo = models.EmailField(null=True, blank=True)

    def __str__(self):
        return self.nombre
    
    created_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True, related_name='doctor_creado')
    updated_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True, related_name='doctor_modificado')

    created_at = models.DateTimeField(auto_now_add=True)  # fecha creación
    updated_at = models.DateTimeField(auto_now=True)      # fecha modificación


class Madre(models.Model):
    nombre = models.CharField(max_length=100)
    edad = models.IntegerField()
    rut = models.CharField(max_length=12, unique=True)
    telefono = models.CharField(max_length=15, null=True, blank=True)
    direccion = models.CharField(max_length=200, null=True, blank=True)
    def __str__(self):
        return self.nombre
    
    created_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True, related_name='madre_creado')
    updated_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True, related_name='madre_modificado')

    created_at = models.DateTimeField(auto_now_add=True)  # fecha creación
    updated_at = models.DateTimeField(auto_now=True)      # fecha modificación


class Parto(models.Model):
    fecha = models.DateField()
    doctor = models.ForeignKey(Doctor, on_delete=models.CASCADE, related_name="partos")
    madre = models.ForeignKey(Madre, on_delete=models.CASCADE, related_name="partos")
    detalles = models.TextField(null=True, blank=True)


    def __str__(self):
        return f"Parto de {self.madre.nombre} el {self.fecha}"
    
    created_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True, related_name='parto_creado')
    updated_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True, related_name='parto_modificado')

    created_at = models.DateTimeField(auto_now_add=True)  # fecha creación
    updated_at = models.DateTimeField(auto_now=True)      # fecha modificación


class RecienNacido(models.Model):
    nombre = models.CharField(max_length=100)
    sexo = models.CharField(max_length=1, choices=[("M", "Masculino"), ("F", "Femenino")])
    peso = models.DecimalField(max_digits=5, decimal_places=2)
    parto = models.ForeignKey(Parto, on_delete=models.CASCADE, related_name="recien_nacidos")
    detalles = models.TextField(null=True, blank=True)

    def __str__(self):
        return self.nombre
    
    created_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True, related_name='recien_nacido_creado')
    updated_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True, related_name='recien_nacido_modificado')

    created_at = models.DateTimeField(auto_now_add=True)  # fecha creación
    updated_at = models.DateTimeField(auto_now=True)      # fecha modificación
