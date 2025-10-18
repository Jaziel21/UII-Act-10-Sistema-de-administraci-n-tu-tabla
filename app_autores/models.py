from django.db import models

class Autor(models.Model):
    nombre = models.CharField(max_length=100)
    apellido = models.CharField(max_length=100)
    nacionalidad = models.CharField(max_length=100, blank=True, null=True)
    fecha_nacimiento = models.DateField(blank=True, null=True)
    bibliografia = models.TextField(blank=True, null=True)
    pagina_web = models.URLField(max_length=255, blank=True, null=True)

    def __str__(self):
        return f'{self.nombre} {self.apellido}'