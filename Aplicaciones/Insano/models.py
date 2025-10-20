from django.db import models

# Create your models here.

class Curso_insano(models.Model):
    codigo=models.CharField(max_length=10, primary_key=True)
    nombre=models.CharField(max_length=50)
    creditos=models.PositiveSmallIntegerField()

    def __str__(self):
        texto="{0} ({1})"
        return texto.format(self.nombre,self.creditos)